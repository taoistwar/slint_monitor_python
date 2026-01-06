import tkinter as tk
from pathlib import Path
from tkinter import filedialog

from common.config import Config
from common.logger import app_logger
from globals import main_ui
from monitor.mixin.color_mixin import ColorMixin
from monitor.mixin.icon_mixin import IconMixin


class FileMixin(ColorMixin, IconMixin):
    def need_confirm_save(self, path):
        """判断是否需要确认保存文件"""
        project_path = Config.get_project_path()
        if project_path and str(path.resolve()).startswith(str(Path(project_path).resolve())):
            return True
        return False

    def open_file_gui(self):
        """显示打开文件对话框"""

        # 创建隐藏的根窗口
        root = tk.Tk()
        root.withdraw()

        # 打开文件选择对话框
        file_path = filedialog.askopenfilename(
            title="Select file",
            filetypes=[
                ("All files", "*.*"),
                ("text files", "*.txt"),
                ("Python files", "*.py"),
                ("Slint files", "*.slint"),
            ],
        )
        root.destroy()
        return file_path

    def open_image_file_gui(self):
        root = tk.Tk()
        root.withdraw()

        file_path = filedialog.askopenfilename(
            title="Select Image",
            filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp *.gif"), ("All files", "*.*")],
        )

        root.destroy()
        return file_path

    def save_image_file_gui(self):
        root = tk.Tk()
        root.withdraw()

        file_path = filedialog.asksaveasfilename(
            title="Save Image",
            defaultextension=".png",
            filetypes=[("Image files", "*.png *.jpg *.jpeg *.bmp *.gif"), ("All files", "*.*")],
        )

        root.destroy()
        return file_path

    def save_file_gui(self, default_name=""):
        """显示保存文件对话框"""
        import tkinter as tk
        from tkinter import filedialog

        # 创建隐藏的根窗口
        root = tk.Tk()
        root.withdraw()

        # 打开保存文件对话框
        file_path = filedialog.asksaveasfilename(
            title="Save file",
            initialfile=default_name,
            defaultextension=".txt",
            filetypes=[
                ("All files", "*.*"),
                ("Text files", "*.txt"),
                ("Python files", "*.py"),
                ("Slint files", "*.slint"),
                ("Markdown files", "*.md"),
                ("SQL files", "*.sql"),
            ],
        )
        root.destroy()
        return file_path

    def confirm_save_gui(self, file_name=""):
        """显示保存文件确认对话框"""
        import tkinter as tk
        from tkinter import messagebox

        # 创建隐藏的根窗口
        root = tk.Tk()
        root.withdraw()

        # 显示确认对话框
        result = messagebox.askyesno(
            title="Confirm Save", message=f"Are you sure you want to save file {file_name}?", icon=messagebox.QUESTION
        )
        root.destroy()
        return result

    def open_folder_gui(self):
        """显示打开文件夹对话框"""
        import tkinter as tk
        from tkinter import filedialog

        # 创建隐藏的根窗口
        root = tk.Tk()
        root.withdraw()

        # 打开文件夹选择对话框
        folder_path = filedialog.askdirectory()
        app_logger.info(f"Selected folder: {folder_path}")
        root.destroy()
        return folder_path

    def load_files(self, folder_path: str) -> list:
        """加载文件夹中的文件和子文件夹"""
        import os

        files_list = []
        folder_path = Path(folder_path)

        items = sorted(
            os.listdir(folder_path), key=lambda x: (not os.path.isdir(os.path.join(folder_path, x)), x.lower())
        )

        for item in items:
            full_path = os.path.join(folder_path, item)
            is_dir = os.path.isdir(full_path)

            # 获取图标和颜色
            icon = self.get_file_icon(item, is_dir)
            color = self.get_file_color(item, is_dir)

            file_item = main_ui.FileItem(
                name=item,
                is_dir=is_dir,
                level=0,
                path=full_path,
                icon=icon,
                color=color,
                expanded=False,  # 初始状态为未展开
            )
            files_list.append(file_item)

        return files_list

    def _get_folder_children(self, folder_path: str, level: int) -> list:
        """获取文件夹的子项作为 FileItem 列表"""
        import os

        path = Path(folder_path)
        if not path.exists() or not path.is_dir():
            return []

        try:
            items = sorted(os.listdir(path), key=lambda x: (not os.path.isdir(os.path.join(path, x)), x.lower()))

            children = []
            for item in items:
                full_path = os.path.join(path, item)
                is_dir = os.path.isdir(full_path)

                icon = self.get_file_icon(item, is_dir)
                color = self.get_file_color(item, is_dir)

                child_item = main_ui.FileItem(
                    name=item,
                    is_dir=is_dir,
                    level=level + 1,
                    path=full_path,
                    icon=icon,
                    color=color,
                    expanded=False,
                )
                children.append(child_item)
            return children
        except Exception as e:
            app_logger.exception(f"Failed to get folder children for {folder_path}: {e}")
            return []

    def rebuild_file_tree(self, items: list, expanded_paths: set) -> list:
        """递归重建文件树，保留展开状态"""
        result = []
        for item in items:
            # Check if this item was expanded
            if item.is_dir and item.path in expanded_paths:
                item.expanded = True
                result.append(item)

                # Load children
                children = self._get_folder_children(item.path, item.level)

                # Recursively process children
                result.extend(self.rebuild_file_tree(children, expanded_paths))
            else:
                result.append(item)
        return result
