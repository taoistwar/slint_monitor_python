import base64
import datetime
import hashlib
import subprocess
import time
import urllib.parse
from pathlib import Path

import slint
from slint import Timer

from common.config import Config
from common.logger import app_logger
from globals import main_ui, settings_config
from monitor.config.keyboard_config import get_keyboard_config
from monitor.mixin.color_mixin import ColorMixin
from monitor.mixin.command_mixin import CommandMixin
from monitor.mixin.editor_mixin import EditorMixin
from monitor.mixin.emoji_mixin import EmojiMixin
from monitor.mixin.file_mixin import FileMixin
from monitor.mixin.i18n_mixin import I18nMixin
from monitor.mixin.icon_mixin import IconMixin
from monitor.mixin.image_mixin import ImageMixin
from monitor.mixin.keyboard_mixin import KeyboardMixin
from monitor.mixin.language_support_mixin import LanguageSupportMixin
from monitor.mixin.notification_mixin import NotificationMixin
from monitor.mixin.theme_mixin import ThemeMixin
from monitor.plugins.manager import PluginManager

# 初始化日志记录器
app_logger.info("Welcome 应用程序启动")


class MainWindow(
    main_ui.MainWindow,
    NotificationMixin,
    FileMixin,
    KeyboardMixin,
    ColorMixin,
    IconMixin,
    EmojiMixin,
    EditorMixin,
    ThemeMixin,
    ImageMixin,
    CommandMixin,
    I18nMixin,
):
    def __init__(self):
        super().__init__()
        app_logger.info("初始化主窗口")

        # 初始化文件列表和编辑器标签
        self.files = slint.ListModel([])
        self.open_editors = slint.ListModel([])
        self.active_editor_index: float = 0  # slint 默认为 float
        self.current_sidebar_view = 0  # 0: Explorer, 1: Search
        self.current_workspace = None
        self.search_results = slint.ListModel([])
        self.active_markdown_blocks = slint.ListModel([])
        self.untitled_count = 0
        self.current_language_code = "zh_CN"  # Track current language code
        self.dev_mode = not Config.is_prod()

        # 初始化通知系统
        self.notifications = slint.ListModel([])
        self.message_tip = ""  # 新增消息提示属性
        self.notification_counter = 0
        self.notification_panel_visible = False

        # 初始化快捷键配置
        self.keyboard_config = get_keyboard_config()
        # 创建命令处理映射
        self._init_command_handlers()

        # Pre-load emoji categories
        self.emoji_categories = slint.ListModel(self.load_emoji_category())

        # 当前按键序列状态
        self.current_key_sequence = []
        self.key_sequence_index = 0

        app_logger.info("主窗口初始化完成")

        # Load and apply theme colors
        self.current_theme_code = settings_config.current_theme_code()
        self.apply_theme(self.current_theme_code, False)

        # Set current language
        self.current_language_code = settings_config.current_language_code()
        self.apply_language(self.current_language_code, False)

        # Update keybinding displays
        self.update_keybinding_displays()

        # Initialize Plugin Manager
        self.plugin_manager = PluginManager(ui_delegate=self)
        self.plugin_manager.load_plugins()

        # Initialize Language Support using composition
        self.language_support = LanguageSupportMixin()
        self.language_support.initialize_language_support(self.open_editors)

    def show_notification(self, message: str, notification_type: int | str = "info", duration: int = 10000):
        """显示通知消息

        Args:
            message: 通知消息文本
            notification_type: 通知类型 (0=info, 1=warning, 2=error, 3=success)
            duration: 持续时间（毫秒），0 表示不自动关闭
        """
        try:
            self.notification_counter += 1
            notification_id = self.notification_counter

            notification_type_enum = self.get_notification_type(notification_type)

            # 创建通知对象
            notification = main_ui.NotificationItem(
                id=notification_id,
                message=message,
                notification_type=notification_type_enum,
                timestamp=int(time.time()),
            )

            # 添加到通知列表
            notifications_list = list(self.notifications)
            notifications_list.append(notification)
            self.notifications = slint.ListModel(notifications_list)
            self.notification_panel_visible = True

            app_logger.info(f"显示通知: {message} (类型: {notification_type})")

            # 如果设置了持续时间，使用 slint Timer 处理自动清除
            if duration > 0:
                Timer.single_shot(datetime.timedelta(milliseconds=duration), self.auto_close_notification)
        except Exception as e:
            app_logger.exception(f"显示通知失败: {e}")

    def auto_close_notification(self):
        """自动关闭通知面板"""
        try:
            self.notification_panel_visible = False
            app_logger.info("通知面板已自动关闭")
        except Exception as e:
            app_logger.exception(f"自动关闭通知面板失败: {e}")

    def show_message(self, message: str, duration: int = 3000):
        """设置状态栏消息

        Args:
            message: 状态栏消息文本
            duration: 持续时间（毫秒），0 表示不自动关闭
        """
        try:
            self.message_tip = message

            # 如果设置了持续时间，使用 slint Timer 处理自动清除
            if duration > 0:
                Timer.single_shot(datetime.timedelta(milliseconds=duration), self.auto_clear_status_bar_message)
        except Exception as e:
            app_logger.exception(f"设置状态栏消息失败: {e}")

    def auto_clear_status_bar_message(self):
        """自动清除状态栏消息"""
        try:
            self.message_tip = ""
        except Exception as e:
            app_logger.exception(f"自动清除状态栏消息失败: {e}")

    @slint.callback
    def clear_status_bar_message(self):
        """清除状态栏消息回调"""
        try:
            self.message_tip = ""
            app_logger.info("清除状态栏消息")
        except Exception as e:
            app_logger.exception(f"清除状态栏消息失败: {e}")

    @slint.callback
    def close_notification(self, notification_id: int):
        """关闭通知（用户手动关闭）"""
        app_logger.info(f"关闭通知请求: ID={notification_id}")
        self.remove_notification(notification_id)

    @slint.callback
    def toggle_notification_panel(self):
        """切换通知面板的可见性"""
        self.notification_panel_visible = not self.notification_panel_visible
        app_logger.info(f"通知面板可见性: {self.notification_panel_visible}")

    @slint.callback
    def close_notification_panel(self):
        """关闭通知面板"""
        self.notification_panel_visible = False
        app_logger.info("通知面板已关闭")

    def remove_notification(self, notification_id: int):
        """从列表中移除通知"""
        try:
            # 移除通知
            notifications_list = list(self.notifications)
            notifications_list = [n for n in notifications_list if n.id != notification_id]
            self.notifications = slint.ListModel(notifications_list)

            app_logger.info(f"移除通知: ID={notification_id}")
        except Exception as e:
            app_logger.exception(f"移除通知失败: {e}")

    @slint.callback  # type: ignore
    def reset_keybindings(self):
        """重置快捷键为默认值"""
        try:
            self.keyboard_config.reset_keybindings()

            # 更新 UI 显示
            self.update_keybinding_displays()

            # 更新对话框中的列表
            all_bindings = self.keyboard_config.get_all_keybindings()
            binding_items = [
                main_ui.KeybindingItem(
                    command=binding["command"],
                    key=binding["key"],
                    when=binding["when"],
                    description=binding["description"],
                )
                for binding in all_bindings
            ]
            self.keyboard_config_items = slint.ListModel(binding_items)

            self.show_notification("快捷键已重置为默认值", notification_type=3)
            app_logger.info("重置快捷键为默认值")
        except Exception as e:
            app_logger.exception(f"重置快捷键失败: {e}")
            self.show_notification(f"重置快捷键失败: {str(e)}", notification_type=2)

    @slint.callback  # type: ignore
    def edit_keybinding(self, command: str, when: str):
        """编辑快捷键绑定 - 开始录制"""
        try:
            app_logger.info(f"开始编辑快捷键: command={command}, when={when}")
            self.is_recording_keybinding = True
            self.recorded_keybinding = ""
            self.editing_command = command
            self.editing_when = when
        except Exception as e:
            app_logger.exception(f"编辑快捷键失败: {e}")
            self.show_notification(f"编辑快捷键失败: {str(e)}", notification_type=2)

    @slint.callback
    def cancel_recording_keybinding(self):
        """取消录制快捷键"""
        self.is_recording_keybinding = False
        self.recorded_keybinding = ""
        self.editing_command = None
        self.editing_when = None
        app_logger.info("取消录制快捷键")

    @slint.callback
    def confirm_recording_keybinding(self):
        """确认录制快捷键"""
        try:
            if not getattr(self, "editing_command", None) or not self.recorded_keybinding:
                return

            # 更新快捷键配置
            self.keyboard_config.update_keybinding(
                command=self.editing_command, key=self.recorded_keybinding, when=self.editing_when
            )

            # 刷新列表
            self.prepare_keyboard_config()
            self.update_keybinding_displays()

            self.is_recording_keybinding = False
            self.recorded_keybinding = ""
            self.editing_command = None
            self.editing_when = None

            self.show_message("快捷键修改成功")
        except Exception as e:
            app_logger.exception(f"保存快捷键失败: {e}")
            self.show_notification(f"保存快捷键失败: {str(e)}", notification_type=2)

    @slint.callback  # type: ignore
    def prepare_keyboard_config(self) -> bool:
        """打开快捷键配置对话框"""
        try:
            # 加载所有键绑定数据
            all_bindings = self.keyboard_config.get_all_keybindings()

            # 转换为 slint 可识别的数据格式
            binding_items = [
                main_ui.KeybindingItem(
                    command=binding["command"],
                    key=binding["key"],
                    when=binding["when"],
                    description=binding["description"],
                )
                for binding in all_bindings
            ]

            # 设置到 UI 属性
            self.keyboard_config_items = slint.ListModel(binding_items)

            app_logger.info("为快捷键配置对话框准备数据完成")
            return True
        except Exception as e:
            app_logger.exception(f"为快捷键配置对话框准备数据失败: {e}")
            self.show_notification(f"为快捷键配置对话框准备数据失败: {str(e)}", notification_type=2)
            return False

    @slint.callback  # type: ignore
    def remove_keybinding(self, command: str, when: str):
        """删除快捷键绑定"""
        try:
            self.keyboard_config.remove_keybinding(command, when)

            # 更新 UI 显示
            self.update_keybinding_displays()

            # 更新对话框中的列表
            all_bindings = self.keyboard_config.get_all_keybindings()
            binding_items = [
                main_ui.KeybindingItem(
                    command=binding["command"],
                    key=binding["key"],
                    when=binding["when"],
                    description=binding["description"],
                )
                for binding in all_bindings
            ]
            self.keyboard_config_dialog.keybindings = slint.ListModel(binding_items)

            self.show_notification("快捷键已删除")
            app_logger.info(f"删除快捷键: command={command}, when={when}")
        except Exception as e:
            app_logger.exception(f"删除快捷键失败: {e}")
            self.show_notification(f"删除快捷键失败: {str(e)}", notification_type=2)

    def update_keybinding_displays(self):
        """Update keybinding displays in Slint UI"""
        try:
            # Map of command to GlobalKeybindings property
            # Note: Slint properties are snake_case
            command_property_map = {
                "file.new": "new_file",
                "file.open": "open_file",
                "file.save": "save_file",
                "file.close": "close_file",
                "file.openFolder": "open_folder",
                "editor.toggleTheme": "toggle_theme",
                "editor.toggleLanguage": "toggle_language",
                "view.commandPalette": "open_command_palette",
                "tools.open": "open_tools",
            }

            # Access GlobalKeybindings from the window instance (self)
            # Since it is exported from the same file as MainWindow, it is available on the instance

            # Create KeybindingsConfig object
            # Note: The struct fields in Python are accessed/constructed using keyword arguments
            # matching the Slint struct definition.
            config_args = {}
            for command, prop_name in command_property_map.items():
                keys = self.keyboard_config.get_keys_for_command(command)
                key_str = keys[0] if keys else ""
                config_args[prop_name] = key_str

                if keys:
                    app_logger.info(f"Updated keybinding display: {prop_name} -> {key_str}")

            # Assign to the keybindings property which is bound to GlobalKeybindings.config
            self.keybindings = main_ui.KeybindingsConfig(**config_args)
        except Exception as e:
            app_logger.exception(f"Failed to update keybinding displays: {e}")

    def init_theme_items(self):
        """Initialize theme items for command palette"""
        try:
            self.all_theme_items = [
                {"label": "浅色主题 (Light)", "description": "默认浅色主题", "code": "light"},
                {"label": "暗色主题 (Dark)", "description": "暗色主题", "code": "dark"},
            ]
            self.theme_items = slint.ListModel(self.all_theme_items)
            app_logger.info("主题选项初始化成功")
        except Exception as e:
            app_logger.exception(f"初始化主题选项失败: {e}")

    def init_language_items(self):
        """Initialize language items for command palette"""
        try:
            supported_languages = self.get_supported_languages()
            language_items = []

            for lang in supported_languages:
                language_items.append(
                    {"label": lang["name"], "description": f"语言代码: {lang['code']}", "code": lang["code"]}
                )

            self.all_language_items = language_items
            self.language_items = slint.ListModel(self.all_language_items)
            app_logger.info("语言选项初始化成功")
        except Exception as e:
            app_logger.exception(f"初始化语言选项失败: {e}")

    def set_current_language(self):
        """Set current language for UI translations"""
        try:
            # Set the current language in the Slint runtime
            if self.translation_object is not None:
                slint.init_translations(self.translation_object)
                app_logger.info(f"设置当前语言: {self.current_language_code}")
            else:
                # If no translation object available, reload the language
                self.translations, self.translation_object = self.load_lang_config(self.current_language_code)
                if self.translation_object is not None:
                    slint.init_translations(self.translation_object)
                    app_logger.info(f"重新加载并设置当前语言: {self.current_language_code}")
                else:
                    app_logger.warning(f"无法获取翻译对象: {self.current_language_code}")
        except Exception as e:
            app_logger.exception(f"设置当前语言失败: {e}")

    def _init_command_handlers(self):
        """初始化命令处理映射"""
        self.command_handlers = {
            "file.new": self.new_untitled_file,
            "file.open": self.open_file,
            "file.save": self.save_current_file,
            "file.saveAll": self.save_all_files,
            "file.close": self._close_current_editor,
            "file.closeAll": self.close_all_editors,
            "edit.undo": self._edit_undo,
            "edit.redo": self._edit_redo,
            "edit.cut": self._edit_cut,
            "edit.copy": self._edit_copy,
            "edit.paste": self._edit_paste,
            "edit.selectAll": self._edit_select_all,
            "view.commandPalette": self._open_command_palette,
            "view.explorer": self._switch_to_explorer,
            "view.search": self._switch_to_search,
            "view.imageEditor": self._switch_to_image_editor,
            "view.keyboardShortcuts": self._show_keyboard_config,
            "editor.toggleTheme": self._toggle_theme,
            "editor.toggleLanguage": self._toggle_language,
            "tools.open": self._open_tools,
            "imageEditor.open": self.open_image_editor,
        }

    @slint.callback  # type: ignore
    def filter_keyboard_config(self, text: str):
        """Filter keyboard configuration items"""
        try:
            text = text.lower()
            all_bindings = self.keyboard_config.get_all_keybindings()

            filtered_bindings = [
                binding
                for binding in all_bindings
                if text in binding["command"].lower()
                or text in binding["key"].lower()
                or text in binding["description"].lower()
                or text in binding["when"].lower()
            ]

            binding_items = [
                main_ui.KeybindingItem(
                    command=binding["command"],
                    key=binding["key"],
                    when=binding["when"],
                    description=binding["description"],
                )
                for binding in filtered_bindings
            ]

            self.keyboard_config_items = slint.ListModel(binding_items)
        except Exception as e:
            app_logger.exception(f"Filter keyboard config failed: {e}")

    @slint.callback  # type: ignore
    def handle_key_event(self, key_char: str, modifiers, repeat: bool, context: str = "global") -> None:
        """处理键盘事件 (从Slint UI调用)
        https://docs.slint.dev/latest/docs/slint/reference/keyboard-input/overview/
        https://docs.slint.dev/latest/docs/slint/reference/keyboard-input/focusscope/

        key_char: 按下的字符
        modifiers: 按下的修饰键, 类型 KeyboardModifiers
        repeat: 是否重复
        """
        # 处理补全窗口的键盘导航
        if getattr(self, "completion_visible", False):
            if key_char == "Down" or key_char == "ArrowDown":
                # 向下选择补全项
                self.completion_selected_index = min(self.completion_selected_index + 1, len(self.completion_items) - 1)
                return
            elif key_char == "Up" or key_char == "ArrowUp":
                # 向上选择补全项
                self.completion_selected_index = max(self.completion_selected_index - 1, 0)
                return
            elif key_char == "Tab" or key_char == "Enter":
                # 确认选择当前补全项
                self.select_completion(self.completion_selected_index)
                return
            elif key_char == "Escape":
                # 关闭补全窗口
                self.close_completion()
                return
            elif not key_char.isalnum() and key_char != "_":
                # 输入非字母数字字符时关闭补全窗口
                self.close_completion()
                return

        key_str = self.gen_key_str(key_char, modifiers, repeat)
        if key_str is None:
            return

        # 如果正在录制快捷键
        if getattr(self, "is_recording_keybinding", False):
            if not repeat:  # 忽略重复按键事件，只记录按下
                self.recorded_keybinding = key_str
            return

        try:
            app_logger.info(f"处理按键: {key_str} in context: {context}")
            command_code = self.keyboard_config.get_command_for_key(key_str, context).get("command", None)
            if command_code is not None:
                if self.execute_command(command_code):
                    app_logger.info(f"成功执行按键绑定命令: {command_code}")
                else:
                    app_logger.warning(f"执行按键绑定命令失败: {command_code}")
        except Exception as e:
            app_logger.exception(f"处理键盘事件失败: {e}")

    @slint.callback  # type: ignore
    def handle_keybingds_event(self, key_char: str, modifiers, repeat: bool, context: str = "global") -> str:
        """处理按键绑定事件"""

        app_logger.exception(repr(key_char))
        key_str = self.gen_key_str(key_char, modifiers, repeat)
        if len(key_str) == 1:
            app_logger.info(f"ignore len(key_str)=1, key_str=: {key_str}")
            return ""
        ignore = self.check_is_ignore(key_char, modifiers, repeat)
        app_logger.info(f"check_is_ignore ${ignore}")

        if ignore:
            return ""

        if key_str is None:
            return ""
        self.recorded_keybinding = key_str
        return key_str

    @slint.callback
    def select_completion(self, index: int) -> None:
        """选择补全项 (从Slint UI调用)"""
        try:
            if (
                hasattr(self, "current_completions")
                and self.current_completions
                and 0 <= index < len(self.current_completions)
            ):
                # 获取选中的补全项
                selected_item = self.current_completions[index]
                app_logger.info(f"选择补全项: {selected_item.label}")

                # 关闭补全窗口
                self.close_completion()
        except Exception as e:
            app_logger.exception(f"选择补全项失败: {e}")

    @slint.callback
    def close_completion(self) -> None:
        """关闭补全窗口 (从Slint UI调用)"""
        try:
            self.completion_visible = False
            # 清理临时变量
            if hasattr(self, "current_sql_block_index"):
                delattr(self, "current_sql_block_index")
            if hasattr(self, "current_completions"):
                delattr(self, "current_completions")
        except Exception as e:
            app_logger.exception(f"关闭补全窗口失败: {e}")

    @slint.callback
    def execute_command(self, command_code: str) -> bool:
        """Execute a command by code"""
        if command_code in self.command_handlers:
            self.command_handlers[command_code]()
            app_logger.info(f"执行内置命令: {command_code}")
        elif self.plugin_manager.has_command(command_code):
            self.plugin_manager.execute_command(command_code)
            app_logger.info(f"执行插件命令: {command_code}")
        else:
            app_logger.warning(f"未找到命令处理程序: {command_code}")
            return False
        return True

    def _close_current_editor(self):
        """关闭当前编辑器"""
        if self.open_editors:
            self.close_editor_tab(self.active_editor_index)

    def _edit_undo(self):
        """撤销操作 (需要在编辑器组件中实现)"""
        app_logger.info("执行撤销操作")
        # 这里需要与编辑器组件通信来实现撤销

    def _edit_redo(self):
        """重做操作 (需要在编辑器组件中实现)"""
        app_logger.info("执行重做操作")
        # 这里需要与编辑器组件通信来实现重做

    def _edit_cut(self):
        """剪切操作 (需要在编辑器组件中实现)"""
        app_logger.info("执行剪切操作")
        # 这里需要与编辑器组件通信来实现剪切

    def _edit_copy(self):
        """复制操作 (需要在编辑器组件中实现)"""
        app_logger.info("执行复制操作")
        # 这里需要与编辑器组件通信来实现复制

    def _edit_paste(self):
        """粘贴操作 (需要在编辑器组件中实现)"""
        app_logger.info("执行粘贴操作")
        # 这里需要与编辑器组件通信来实现粘贴

    def _edit_select_all(self):
        """全选操作 (需要在编辑器组件中实现)"""
        app_logger.info("执行全选操作")
        # 这里需要与编辑器组件通信来实现全选

    def _open_command_palette(self):
        """打开命令面板"""
        app_logger.info("打开命令面板")
        self.show_command_palette()

    def _switch_to_explorer(self):
        """切换到资源管理器视图"""
        self.switch_sidebar_view(0)

    def _switch_to_search(self):
        """切换到搜索视图"""
        self.switch_sidebar_view(1)

    def _switch_to_image_editor(self):
        """切换到图片编辑器视图"""
        self.open_image_editor()

    def _show_keyboard_config(self):
        """显示快捷键配置对话框"""
        self.show_keyboard_config()

    def _toggle_theme(self):
        """切换主题"""
        self.show_theme_palette()

    def _toggle_language(self):
        """切换语言"""
        self.show_language_palette()

    def _open_tools(self):
        """Open the tools editor"""
        try:
            # Check if tools tab is already open
            editors_list = list(self.open_editors)
            for idx, editor in enumerate(editors_list):
                if editor.editor_type == "tool":
                    self.active_editor_index = int(idx)
                    app_logger.info("Switching to existing Tools tab")
                    return

            # Create new tools tab
            new_tab = main_ui.EditorTab(
                name="Tools",
                path="",
                content="",
                is_modified=False,
                icon="💎",  # You might need to ensure this icon exists or use a default
                editor_type="tool",
            )

            editors_list.append(new_tab)
            self.open_editors = slint.ListModel(editors_list)
            self.active_editor_index = int(len(editors_list) - 1)

            app_logger.info("Opened Tools tab")
        except Exception as e:
            app_logger.exception(f"Failed to open tools: {e}")

    @slint.callback
    def open_image_editor(self, image_path: str = ""):
        """Open the image editor tab"""
        try:
            # Create new image editor tab
            tab_name = "Image Editor"
            if image_path:
                tab_name = Path(image_path).name
                image_data = slint.Image.load_from_path(image_path)
            else:
                image_data = slint.Image()

            new_tab = main_ui.EditorTab(
                name=tab_name,
                path=image_path,
                content="",
                image_data=image_data,
                is_modified=False,
                icon="🖼️",
                editor_type="image",
            )

            editors_list = list(self.open_editors)
            editors_list.append(new_tab)
            self.open_editors = slint.ListModel(editors_list)
            self.active_editor_index = int(len(editors_list) - 1)

            app_logger.info(f"Opened Image Editor tab: {tab_name}")
        except Exception as e:
            app_logger.exception(f"Failed to open image editor: {e}")

    @slint.callback
    def tool_url_encode(self, text: str) -> str:
        try:
            return urllib.parse.quote(text, safe="")
        except Exception as e:
            return f"Error: {e}"

    @slint.callback
    def tool_url_decode(self, text: str) -> str:
        try:
            return urllib.parse.unquote(text)
        except Exception as e:
            return f"Error: {e}"

    @slint.callback
    def tool_timestamp_to_date(self, text: str, unit: str) -> str:
        try:
            ts = float(text)
            if unit == "ms":
                ts /= 1000.0
            dt = datetime.datetime.fromtimestamp(ts)
            return dt.strftime("%Y-%m-%d %H:%M:%S.%f")
        except Exception as e:
            return f"Error: {e}"

    @slint.callback
    def tool_date_to_timestamp(self, text: str, unit: str) -> str:
        try:
            dt = datetime.datetime.strptime(text, "%Y-%m-%d %H:%M:%S.%f")
            ts = dt.timestamp()
            if unit == "ms":
                ts *= 1000.0
                return str(int(ts))
            return str(int(ts))  # Return integer for seconds too, usually preferred
        except Exception as e:
            return f"Error: {e}"

    @slint.callback
    def tool_base64_encode(self, text: str) -> str:
        try:
            return base64.b64encode(text.encode("utf-8")).decode("utf-8")
        except Exception as e:
            return f"Error: {e}"

    @slint.callback
    def tool_base64_decode(self, text: str) -> str:
        try:
            return base64.b64decode(text).decode("utf-8")
        except Exception as e:
            return f"Error: {e}"

    @slint.callback
    def get_current_timestamp(self) -> str:
        ts = time.time()
        dt = datetime.datetime.fromtimestamp(ts)
        formatted_date = dt.strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]
        return f"{int(ts)} | {formatted_date}"

    @slint.callback
    def get_current_timestamp_int(self) -> str:
        """Get current timestamp as integer string"""
        return str(int(time.time()))

    @slint.callback
    def get_current_timestamp_formatted(self) -> str:
        """Get formatted current time"""
        dt = datetime.datetime.fromtimestamp(time.time())
        return dt.strftime("%Y-%m-%d %H:%M:%S.%f")[:-3]

    @slint.callback
    def copy_to_clipboard(self, text: str):
        try:
            subprocess.run(["clip"], input=text.strip().encode("utf-8"), check=True)
            app_logger.info(f"Copied to clipboard: `{text}`")
        except Exception as e:
            app_logger.exception(f"Failed to copy to clipboard: {e}")

    @slint.callback
    def tool_calculate_hash(self, text: str, algo: str) -> str:
        try:
            text_bytes = text.encode("utf-8")
            if algo == "MD5":
                return hashlib.md5(text_bytes).hexdigest()
            elif algo == "SHA-1":
                return hashlib.sha1(text_bytes).hexdigest()
            elif algo == "SHA-224":
                return hashlib.sha224(text_bytes).hexdigest()
            elif algo == "SHA-256":
                return hashlib.sha256(text_bytes).hexdigest()
            elif algo == "SHA-384":
                return hashlib.sha384(text_bytes).hexdigest()
            elif algo == "SHA-512":
                return hashlib.sha512(text_bytes).hexdigest()
            else:
                return "Error: Unsupported algorithm"
        except Exception as e:
            return f"Error: {e}"

    @slint.callback
    def image_editor_load_image(self):
        """Load an image file for editing"""
        try:
            file_path = self.open_image_file_gui()
            if file_path:
                # Load the image using slint.Image.load_from_path
                image_data = slint.Image.load_from_path(file_path)
                app_logger.info(f"Loading image: {file_path}")

                # Update the current tab's path to the loaded image
                self.image_editor_apply_image(file_path, image_data)
                self.show_message(f"Image loaded: {Path(file_path).name}")
            else:
                self.show_message("No image selected")
        except Exception as e:
            app_logger.exception(f"Failed to load image: {e}")
            self.show_notification(f"Failed to load image: {str(e)}", notification_type=2)

    def image_editor_apply_image(self, file_path: str, image_data: slint.Image):
        """Apply the edited image to the current tab
        file_path: str
            the original file path
        image_data: slint.Image
            maybe load from original file path, or use the edited image
        """
        editors_list = list(self.open_editors)
        current_index = int(self.active_editor_index)
        if 0 <= current_index < len(editors_list):
            current_tab = editors_list[current_index]
            if current_tab.editor_type == "image":
                # Update the tab path to the new image
                updated_tab = main_ui.EditorTab(
                    name=Path(file_path).name,
                    path=file_path,
                    image_data=image_data,
                    content="",
                    is_modified=current_tab.is_modified,
                    icon=current_tab.icon,
                    editor_type=current_tab.editor_type,
                )
                editors_list[current_index] = updated_tab
                self.open_editors = slint.ListModel(editors_list)

    @slint.callback
    def image_editor_save_image(
        self,
        original_path: str,
        scale: float,
        rotation: float,
        brightness: int,
        contrast: int,
        saturation: int,
        crop_x: int,
        crop_y: int,
        crop_width: int,
        crop_height: int,
    ):
        """Save the edited image with crop parameters"""
        try:
            save_path = self.save_image_file_gui()
            if save_path:
                app_logger.info(f"Saving image to: {save_path}")
                self.deal_and_save_image_slint(
                    original_path,
                    scale,
                    rotation,
                    brightness,
                    contrast,
                    saturation,
                    crop_x,
                    crop_y,
                    crop_width,
                    crop_height,
                    save_path,
                )
                # Reload the saved image to update the UI
                saved_image_data = slint.Image.load_from_path(save_path)
                self.image_editor_apply_image(save_path, saved_image_data)
                self.show_message(f"Image saved: {Path(save_path).name}")
            else:
                app_logger.info("Save cancelled")
        except Exception as e:
            app_logger.exception(f"Failed to save image: {e}")
            self.show_notification(f"Failed to save image: {str(e)}", notification_type=2)

    @slint.callback
    def image_editor_apply_basic_edit(
        self,
        src_path: str,
        scale: float,
        rotation: float,
        brightness: int,
        contrast: int,
        saturation: int,
        crop_x: int,
        crop_y: int,
        crop_width: int,
        crop_height: int,
    ):
        """Apply basic image edits (scale, rotation, brightness, contrast, saturation) with crop parameters"""
        try:
            app_logger.info(
                f"Applying basic edits: scale={scale}, rotation={rotation}, "
                f"brightness={brightness}, contrast={contrast}, saturation={saturation}, "
                f"crop_x={crop_x}, crop_y={crop_y}, crop_width={crop_width}, crop_height={crop_height}"
            )

            # Load the original image
            if not src_path:
                self.show_notification("No image to edit", notification_type=2)
                return

            image_data = self.deal_image_slint(
                src_path,
                scale,
                rotation,
                brightness,
                contrast,
                saturation,
                crop_x,
                crop_y,
                crop_width,
                crop_height,
            )
            self.image_editor_apply_image(src_path, image_data)
        except Exception as e:
            app_logger.exception(f"Failed to apply basic edits: {e}")
            self.show_notification(f"Failed to apply edits: {str(e)}", notification_type=2)

    @slint.callback
    def image_editor_apply_ai_edit(self, path: str, prompt: str):
        """Apply AI-based image editing"""
        try:
            app_logger.info(f"Applying AI edit with prompt: {prompt}")
            self.show_notification("AI edit applied successfully", notification_type=3)
        except Exception as e:
            app_logger.exception(f"Failed to apply AI edit: {e}")
            self.show_notification(f"Failed to apply AI edit: {str(e)}", notification_type=2)

    @slint.callback  # type: ignore
    def open_file(self):
        """打开文件对话框"""
        try:
            file_path = self.open_file_gui()
            if file_path:
                app_logger.info(f"选择文件: {file_path}")
                # 直接调用 file_selected 来打开文件
                self.file_selected(file_path)
        except Exception as e:
            app_logger.exception(f"打开文件失败: {e}")

    @slint.callback  # type: ignore
    def open_folder(self):
        """打开文件夹对话框"""
        try:
            file_path = self.open_folder_gui()
            if file_path:
                if self.current_workspace == file_path:
                    return

                files_list = self.load_files(file_path)
                # 更新 Slint 模型
                self.files = slint.ListModel(files_list)
                self.current_workspace = file_path
                app_logger.info(f"加载了 {len(files_list)} 个文件/目录")

        except Exception as e:
            app_logger.exception(f"打开文件夹失败: {e}")

    @slint.callback  # type: ignore
    def close_folder_clicked(self):
        """关闭当前打开的文件夹"""
        try:
            # 清空文件列表和当前工作区
            self.files = slint.ListModel([])
            self.current_workspace = ""
            app_logger.info("关闭了当前文件夹")
            self.open_editors = slint.ListModel([])
            app_logger.info("关闭了所有打开的文件标签")
            self.active_editor_index = int(0)
            app_logger.info("重置了当前活动文件标签索引")

        except Exception as e:
            app_logger.exception(f"关闭文件夹失败: {e}")

    @slint.callback  # type: ignore
    def file_selected(self, file_path: str):
        """文件被选中，在新标签中打开或切换到已有标签"""
        try:
            app_logger.info(f"打开文件: {file_path}")
            path = Path(file_path)

            if not path.exists() or not path.is_file():
                self.show_notification(f"文件不存在: {file_path}", notification_type="error")
                return

            # 检查文件是否已经打开
            editors_list = list(self.open_editors)
            for idx, editor in enumerate(editors_list):
                if editor.path == file_path:
                    # 文件已打开，切换到该标签
                    self.active_editor_index = int(idx)
                    self.current_language_mode = self.get_language_mode(file_path)
                    app_logger.info(f"切换到已打开的标签: {path.name}")
                    return

            # Determine editor type
            editor_type = self.get_editor_type(file_path)
            app_logger.info(f"File: {path.name}, Type: {editor_type}")

            # If image file, use image editor directly
            if editor_type == "image":
                self.open_image_editor(file_path)
                return

            content = self.read_file_content(editor_type, path)

            # 获取文件图标
            icon = self.get_file_icon(path.name, False)

            app_logger.info(f"file content: {content}")

            if editor_type == "binary":
                content = self.get_read_fail_content(editor_type)
            new_tab = main_ui.EditorTab(
                name=path.name, path=file_path, content=content, is_modified=False, icon=icon, editor_type=editor_type
            )

            editors_list.append(new_tab)
            self.open_editors = slint.ListModel(editors_list)
            self.active_editor_index = int(len(editors_list) - 1)

            # Update language mode
            language_mode = self.get_language_mode(file_path)
            self.current_language_mode = language_mode

            # 集成语言支持功能
            if editor_type != "binary":
                # 启动语言服务器
                self.language_support.start_language_server(file_path, language_mode)
                # 应用语法高亮
                highlighted_content = self.language_support.apply_syntax_highlighting(content, language_mode)
                # 更新编辑器内容显示高亮
                new_tab.content = highlighted_content

            # Update markdown blocks
            if editor_type == "markdown":
                self.update_active_markdown_blocks(content)
            else:
                self.active_markdown_blocks = slint.ListModel([])

            app_logger.info(f"在新标签中打开文件: {path.name}")

            # Trigger focus
            self.focus_trigger += 1

        except Exception:
            app_logger.exception("处理文件选择失败")
            # 显示错误通知
            self.show_notification(f"打开文件失败: {path.name}", notification_type=1, duration=3000)

    @slint.callback  # type: ignore
    def toggle_folder(self, folder_path: str):
        """切换文件夹的展开/折叠状态"""
        try:
            import os

            app_logger.info(f"切换文件夹: {folder_path}")

            # 获取当前文件列表
            files_list = list(self.files)

            # 查找被点击的文件夹
            folder_index = -1
            for i, item in enumerate(files_list):
                if item.path == folder_path and item.is_dir:
                    folder_index = i
                    break

            if folder_index == -1:
                app_logger.warning(f"未找到文件夹: {folder_path}")
                return

            folder_item = files_list[folder_index]

            # 切换展开状态
            if folder_item.expanded:
                # 折叠：移除所有子项
                folder_item.expanded = False
                files_list[folder_index] = folder_item

                # 移除该文件夹下的所有子项
                folder_level = folder_item.level
                i = folder_index + 1
                while i < len(files_list) and files_list[i].level > folder_level:
                    files_list.pop(i)

            else:
                # 展开：加载并插入子项
                folder_item.expanded = True
                files_list[folder_index] = folder_item

                # 加载子项
                try:
                    path = Path(folder_path)
                    items = sorted(
                        os.listdir(path), key=lambda x: (not os.path.isdir(os.path.join(path, x)), x.lower())
                    )

                    children = []
                    for item in items:
                        full_path = os.path.join(path, item)
                        is_dir = os.path.isdir(full_path)

                        icon = self.get_file_icon(item, is_dir)
                        color = self.get_file_color(item, is_dir)

                        child_item = main_ui.FileItem(
                            name=item,
                            is_dir=is_dir,
                            level=folder_item.level + 1,
                            path=full_path,
                            icon=icon,
                            color=color,
                            expanded=False,
                        )
                        children.append(child_item)

                    # 插入子项到文件夹后面
                    for i, child in enumerate(children):
                        files_list.insert(folder_index + 1 + i, child)

                except Exception as e:
                    app_logger.exception(f"加载文件夹内容失败: {e}")

            # 更新 Slint 模型
            self.files = slint.ListModel(files_list)

        except Exception as e:
            app_logger.exception(f"切换文件夹失败: {e}")

    @slint.callback  # type: ignore
    def switch_editor_tab(self, raw_index):
        """切换到指定的编辑器标签"""
        try:
            index = int(raw_index)
            if 0 <= index < len(self.open_editors):
                self.active_editor_index = int(index)
                editors_list = list(self.open_editors)

                # Update language mode
                active_tab = editors_list[index]
                self.current_language_mode = self.get_language_mode(active_tab.path)

                # Update markdown blocks
                if active_tab.editor_type == "markdown":
                    self.update_active_markdown_blocks(active_tab.content)
                else:
                    self.active_markdown_blocks = slint.ListModel([])

                app_logger.info(f"切换到标签: {editors_list[index].name}")

                # Trigger focus
                self.focus_trigger += 1
        except Exception as e:
            app_logger.exception(f"切换标签失败: {e}")

    @slint.callback  # type: ignore
    def close_editor_tab(self, raw_index):
        """关闭指定的编辑器标签"""
        try:
            index = int(raw_index)
            app_logger.debug(f"关闭标签index: {index}, raw_index={raw_index}")
            editors_list = list(self.open_editors)
            if 0 <= index < len(editors_list):
                closed_tab = editors_list[index]
                app_logger.info(f"关闭标签: {closed_tab.name}")

                # 通知语言服务器文件已关闭
                if closed_tab.editor_type != "binary" and closed_tab.path:
                    self.language_support.did_close_file(closed_tab.path)

                # 移除标签
                editors_list.pop(index)
                self.open_editors = slint.ListModel(editors_list)

                # 调整活动标签索引
                if len(editors_list) == 0:
                    self.active_editor_index = int(0)
                elif index <= self.active_editor_index:
                    self.active_editor_index = int(max(0, self.active_editor_index - 1))

                app_logger.info(f"self.active_editor_index: {type(self.active_editor_index)}")

                # Update language mode
                if len(editors_list) > 0:
                    active_tab = editors_list[int(self.active_editor_index)]
                    self.current_language_mode = self.get_language_mode(active_tab.path)

                    if active_tab.editor_type == "markdown":
                        self.update_active_markdown_blocks(active_tab.content)
                    else:
                        self.active_markdown_blocks = slint.ListModel([])
                else:
                    self.current_language_mode = "Plain Text"
                    self.active_markdown_blocks = slint.ListModel([])

        except Exception as e:
            app_logger.exception(f"关闭标签失败: {e}")

    @slint.callback  # type: ignore
    def save_file(self, content: str):
        """保存当前活动标签的文件内容"""
        try:
            editors_list = list(self.open_editors)
            active_editor_index = int(self.active_editor_index)
            if 0 <= active_editor_index < len(editors_list):
                active_tab = editors_list[active_editor_index]

                # 如果文件没有路径（未命名文件），先弹出保存对话框
                if not active_tab.path:
                    # 使用当前标签名作为默认文件名
                    file_path = self.save_file_gui(active_tab.name)

                    if not file_path:
                        app_logger.info("用户取消保存")
                        return

                    # 更新标签路径和名称
                    path = Path(file_path)
                    active_tab.path = file_path
                    active_tab.name = path.name

                    # 更新图标
                    icon = self.get_file_icon(path.name, False)
                    active_tab.icon = icon
                else:
                    path = Path(active_tab.path)

                # 检查文件是否需要二次确认保存
                if self.need_confirm_save(path):
                    # 显示确认保存对话框
                    if not self.confirm_save_gui(active_tab.name):
                        app_logger.info("用户取消保存项目文件")
                        return

                # 保存文件
                path.write_text(content, encoding="utf-8")

                # 更新标签内容并清除修改标记
                active_tab.content = content
                active_tab.is_modified = False
                editors_list[active_editor_index] = active_tab
                self.open_editors = slint.ListModel(editors_list)

                # 通知语言服务器文件内容已更新
                if active_tab.editor_type != "binary":
                    language_mode = self.get_language_mode(active_tab.path).lower()
                    if language_mode in self.language_support.language_servers:
                        client = self.language_support.language_servers[language_mode]
                        client.did_change(active_tab.path, content, 1)

                app_logger.info(f"文件已保存: {active_tab.name}")
                # 显示成功通知
                self.show_notification(f"文件已保存: {active_tab.name}", notification_type=3, duration=3000)
            else:
                app_logger.warning("没有打开的文件，无法保存")
        except Exception as e:
            app_logger.exception(f"保存文件失败: {e}")
            # 显示错误通知
            self.show_notification(f"保存文件失败: {str(e)}", notification_type=2, duration=10000)

    @slint.callback  # type: ignore
    def save_current_file(self):
        """从菜单保存当前活动的文件"""
        try:
            editors_list = list(self.open_editors)
            active_editor_index = int(self.active_editor_index)
            if 0 <= active_editor_index < len(editors_list):
                # 切换 save_trigger 来触发编辑器保存
                # 这会触发编辑器的 changed save_trigger 回调，从而调用 save(editor.text)
                self.save_trigger = not self.save_trigger
                app_logger.info("触发保存当前文件")
            else:
                app_logger.warning("没有打开的文件，无法保存")
        except Exception as e:
            app_logger.exception(f"保存当前文件失败: {e}")

    @slint.callback  # type: ignore
    def close_current_file(self):
        """从菜单关闭当前活动的文件"""
        try:
            self._close_current_editor()
            app_logger.info("关闭当前文件")
        except Exception as e:
            app_logger.exception(f"关闭当前文件失败: {e}")

    @slint.callback  # type: ignore
    def switch_sidebar_view(self, view_index: int):
        """切换侧边栏视图（资源管理器/搜索/图片编辑器）"""
        try:
            self.current_sidebar_view = view_index
            if view_index == 0:
                view_name = "资源管理器"
            elif view_index == 1:
                view_name = "搜索"
            elif view_index == 2:
                view_name = "图片编辑器"
                self.open_image_editor()
            else:
                view_name = "未知"
            app_logger.info(f"切换到视图: {view_name}")
        except Exception as e:
            app_logger.exception(f"切换视图失败: {e}")

    def _search_files(self, query: str, include: str, exclude: str) -> list:
        """Helper to search files and return matches"""
        results = []
        workspace_path = Path(self.current_workspace) if self.current_workspace else Path.cwd()

        # Default patterns
        include_pattern = include if include else "**/*"
        exclude_patterns = [p.strip() for p in exclude.split(",")] if exclude else []
        exclude_patterns.extend([".git", "__pycache__", "node_modules", ".venv", "venv", "*.pyc"])

        app_logger.info(f"搜索路径: {workspace_path}")

        for file_path in workspace_path.rglob(include_pattern):
            if not file_path.is_file():
                continue

            # Check exclusions
            is_excluded = False
            for pattern in exclude_patterns:
                if file_path.match(pattern):
                    is_excluded = True
                    break
            if is_excluded:
                continue

            try:
                try:
                    content = file_path.read_text(encoding="utf-8")
                except UnicodeDecodeError:
                    content = file_path.read_text(encoding="latin-1")

                lines = content.splitlines()
                for i, line in enumerate(lines):
                    if query.lower() in line.lower():
                        results.append(
                            {
                                "file_name": file_path.name,
                                "file_path": str(file_path.relative_to(workspace_path)),
                                "line_number": i + 1,
                                "line_content": line.strip(),
                                "full_path": file_path,  # Store full path for internal use
                            }
                        )

                        if len(results) > 1000:
                            break

                if len(results) > 1000:
                    break

            except Exception:
                continue

        return results

    @slint.callback  # type: ignore
    def perform_search(self, query: str, replace_text: str, include: str, exclude: str):
        """执行搜索"""
        try:
            app_logger.info(f"搜索: query='{query}', include='{include}', exclude='{exclude}'")

            if not query:
                app_logger.warning("搜索查询为空")
                self.search_results = slint.ListModel([])
                return

            results = self._search_files(query, include, exclude)
            app_logger.info(f"搜索完成，找到 {len(results)} 个结果")

            # Group results by file
            grouped_results = {}
            for res in results:
                file_path = res["file_path"]
                if file_path not in grouped_results:
                    grouped_results[file_path] = {
                        "file_name": res["file_name"],
                        "file_path": file_path,
                        "matches": [],
                        "expanded": True,  # Default to expanded
                    }

                grouped_results[file_path]["matches"].append(
                    {
                        "line_number": res["line_number"],
                        "line_content": res["line_content"],
                    }
                )

            # Convert to Slint models
            ui_results = []
            for _, data in grouped_results.items():
                matches_model = slint.ListModel(data["matches"])
                ui_results.append(
                    {
                        "file_name": data["file_name"],
                        "file_path": data["file_path"],
                        "matches": matches_model,
                        "expanded": data["expanded"],
                    }
                )

            self.search_results = slint.ListModel(ui_results)

        except Exception as e:
            app_logger.exception(f"搜索失败: {e}")
            self.search_results = slint.ListModel([])

    @slint.callback  # type: ignore
    def perform_replace_all(self, query: str, replacement: str, include: str, exclude: str):
        """执行全部替换"""
        try:
            app_logger.info(f"替换: query='{query}', replacement='{replacement}')")

            if not query:
                app_logger.warning("搜索查询为空")
                return

            # 1. Find all matches
            results = self._search_files(query, include, exclude)
            if not results:
                app_logger.info("未找到匹配项")
                return

            # 2. Group by file
            files_to_modify = {}
            for res in results:
                full_path = res["full_path"]
                if full_path not in files_to_modify:
                    files_to_modify[full_path] = []
                files_to_modify[full_path].append(res)

            # 3. Modify files
            modified_count = 0
            for file_path, file_results in files_to_modify.items():
                try:
                    # Read content
                    try:
                        content = file_path.read_text(encoding="utf-8")
                        encoding = "utf-8"
                    except UnicodeDecodeError:
                        content = file_path.read_text(encoding="latin-1")
                        encoding = "latin-1"

                    # Perform replacement
                    # Note: simple string replace for now, case-insensitive logic is tricky with simple replace
                    # Using regex for case-insensitive replace if needed, but for now standard replace
                    # If query was found case-insensitively, we might replace wrong casing if we use simple replace
                    # For safety, let's use re.sub with IGNORECASE if we want to match search behavior

                    import re

                    pattern = re.compile(re.escape(query), re.IGNORECASE)
                    new_content, count = pattern.subn(replacement, content)

                    if count > 0:
                        file_path.write_text(new_content, encoding=encoding)
                        modified_count += 1
                        app_logger.info(f"已修改文件: {file_path}")

                except Exception as e:
                    app_logger.exception(f"修改文件失败 {file_path}: {e}")

            app_logger.info(f"替换完成，修改了 {modified_count} 个文件")

            # Refresh search results (should be empty if all replaced)
            self.perform_search(query, replacement, include, exclude)

        except Exception as e:
            app_logger.exception(f"替换失败: {e}")

    @slint.callback  # type: ignore
    def open_file_at_line(self, file_path: str, line_number: int):
        """打开文件并跳转到指定行"""
        try:
            app_logger.info(f"打开文件: {file_path} at line {line_number}")

            full_path = Path(self.current_workspace or ".") / file_path
            if not full_path.exists():
                app_logger.exception(f"文件不存在: {full_path}")
                return

            # Reuse existing file_selected logic to open/switch to file
            self.file_selected(str(full_path))

            # TODO: Implement scrolling to specific line
            # This requires exposing TextEdit control or cursor position property

        except Exception as e:
            app_logger.exception(f"打开文件失败: {e}")

    @slint.callback  # type: ignore
    def toggle_search_result_expanded(self, index: int):
        """切换搜索结果文件的展开/折叠状态"""
        try:
            results_list = list(self.search_results)
            if 0 <= index < len(results_list):
                item = results_list[index]
                # Toggle expanded state
                # Note: We need to create a new dict/object to update the model item if it's immutable,
                # or just update the field if Slint supports it.
                # Since we are using dicts converted to structs, we might need to replace the item.

                # Create a new item with toggled expanded state
                new_item = {
                    "file_name": item.file_name,
                    "file_path": item.file_path,
                    "matches": item.matches,
                    "expanded": not item.expanded,
                }

                results_list[index] = new_item
                self.search_results = slint.ListModel(results_list)

        except Exception as e:
            app_logger.exception(f"切换搜索结果展开状态失败: {e}")

    def parse_markdown(self, content: str) -> list:
        """Parse markdown content into blocks"""
        blocks = []
        lines = content.splitlines()
        # Handle empty file
        if not lines:
            return [{"type": "paragraph", "content": "", "display_content": "", "is_editing": False}]

        i = 0
        while i < len(lines):
            line = lines[i]
            stripped = line.strip()

            if stripped.startswith("```"):
                # Code block
                block_content = [line]
                i += 1
                while i < len(lines) and not lines[i].strip().startswith("```"):
                    block_content.append(lines[i])
                    i += 1
                if i < len(lines):
                    block_content.append(lines[i])
                    i += 1
                full_content = "\n".join(block_content)
                blocks.append(
                    {
                        "type": "code",
                        "content": full_content,
                        "display_content": full_content,  # Code blocks display raw content usually
                        "is_editing": False,
                    }
                )
                continue

            if stripped.startswith("#"):
                # Header
                level = len(stripped.split()[0])
                # Strip # and spaces for display
                display_text = stripped.lstrip("#").strip()
                blocks.append(
                    {
                        "type": f"header{min(level, 3)}",
                        "content": line,
                        "display_content": display_text,
                        "is_editing": False,
                    }
                )
                i += 1
                continue

            if stripped.startswith("- ") or stripped.startswith("* "):
                # List item
                # Strip marker for display
                display_text = stripped[2:].strip()
                blocks.append(
                    {"type": "list_item", "content": line, "display_content": display_text, "is_editing": False}
                )
                i += 1
                continue

            # Paragraph
            para_lines = [line]
            i += 1
            while i < len(lines):
                next_line = lines[i]
                next_stripped = next_line.strip()
                if (
                    next_stripped == ""
                    or next_stripped.startswith("#")
                    or next_stripped.startswith("```")
                    or next_stripped.startswith("- ")
                    or next_stripped.startswith("* ")
                ):
                    break
                para_lines.append(next_line)
                i += 1

            full_para = "\n".join(para_lines)
            blocks.append(
                {"type": "paragraph", "content": full_para, "display_content": full_para, "is_editing": False}
            )

            # Handle blank line separator
            if i < len(lines) and lines[i].strip() == "":
                blocks.append({"type": "paragraph", "content": "", "display_content": "", "is_editing": False})
                i += 1

        return blocks

    def update_active_markdown_blocks(self, content: str):
        """Update the active markdown blocks model"""
        try:
            blocks = self.parse_markdown(content)
            slint_blocks = []
            for b in blocks:
                slint_blocks.append(
                    {
                        "type": b["type"],
                        "content": b["content"],
                        "display_content": b["display_content"],
                        "is_editing": b["is_editing"],
                    }
                )
            self.active_markdown_blocks = slint.ListModel(slint_blocks)
        except Exception as e:
            app_logger.exception(f"Failed to update markdown blocks: {e}")

    @slint.callback  # type: ignore
    def update_markdown_block(self, raw_index, content: str):
        """Update a specific markdown block content"""
        try:
            index = int(raw_index)
            blocks = list(self.active_markdown_blocks)
            if 0 <= index < len(blocks):
                block = blocks[index]
                block["content"] = content
                blocks[index] = block
                self.active_markdown_blocks = slint.ListModel(blocks)

                # Reconstruct full content and update editor tab
                full_content = "\n".join(b["content"] for b in blocks)

                editors_list = list(self.open_editors)
                if 0 <= self.active_editor_index < len(editors_list):
                    active_tab = editors_list[int(self.active_editor_index)]
                    active_tab.content = full_content
                    active_tab.is_modified = True
                    editors_list[int(self.active_editor_index)] = active_tab
                    self.open_editors = slint.ListModel(editors_list)

        except Exception as e:
            app_logger.exception(f"Failed to update markdown block: {e}", e)

    @slint.callback  # type: ignore
    def set_markdown_block_editing(self, raw_index, is_editing: bool):
        """Set editing state for a markdown block"""
        try:
            index = int(raw_index)
            # If turning off editing, re-parse to update structure
            if not is_editing:
                editors_list = list(self.open_editors)
                if 0 <= self.active_editor_index < len(editors_list):
                    content = editors_list[int(self.active_editor_index)].content
                    self.update_active_markdown_blocks(content)
                return

            blocks = list(self.active_markdown_blocks)

            # If turning on editing, turn off others
            if is_editing:
                for i, b in enumerate(blocks):
                    if b["is_editing"]:
                        b["is_editing"] = False
                        blocks[i] = b

            if 0 <= index < len(blocks):
                block = blocks[index]
                block["is_editing"] = is_editing
                blocks[index] = block
                self.active_markdown_blocks = slint.ListModel(blocks)
        except Exception as e:
            app_logger.exception(f"Failed to set markdown block editing: {e}")

    @slint.callback  # type: ignore
    def new_untitled_file(self):
        """Create a new untitled file"""
        try:
            self.untitled_count += 1
            name = f"Untitled-{self.untitled_count}"

            # Create new tab
            new_tab = main_ui.EditorTab(
                name=name,
                path="",  # Empty path indicates untitled
                content="",
                is_modified=True,  # Mark as modified so it prompts/indicates save needed
                icon="📄",
                editor_type="text",
            )

            editors_list = list(self.open_editors)
            editors_list.append(new_tab)
            self.open_editors = slint.ListModel(editors_list)

            # Switch to new tab
            self.switch_editor_tab(len(editors_list) - 1)

            app_logger.info(f"Created new file: {name}")

        except Exception as e:
            app_logger.exception(f"Failed to create new file: {e}")

    @slint.callback  # type: ignore
    def save_all_files(self):
        """Save all modified files"""
        try:
            editors_list = list(self.open_editors)
            updated_editors = []

            for i, tab in enumerate(editors_list):
                if tab.is_modified:
                    if tab.path:
                        # Save existing file
                        try:
                            Path(tab.path).write_text(tab.content, encoding="utf-8")
                            tab.is_modified = False
                            app_logger.info(f"Saved file: {tab.path}")
                        except Exception as e:
                            app_logger.exception(f"Failed to save {tab.path}: {e}")
                    else:
                        # Untitled file - for now just log, ideally prompt save as
                        app_logger.warning(f"Cannot auto-save untitled file: {tab.name}")

                updated_editors.append(tab)

            self.open_editors = slint.ListModel(updated_editors)
            app_logger.info("Save all completed")

        except Exception as e:
            app_logger.exception(f"Failed to save all files: {e}")

    @slint.callback  # type: ignore
    def close_all_editors(self):
        """Close all open editors"""
        try:
            # TODO: Check for unsaved changes and prompt
            self.open_editors = slint.ListModel([])
            self.active_editor_index = int(0)
            self.active_markdown_blocks = slint.ListModel([])
            self.current_language_mode = "Plain Text"
            app_logger.info("Closed all editors")

        except Exception as e:
            app_logger.exception(f"Failed to close all editors: {e}")

    @slint.callback  # type: ignore
    def new_file(self):
        """Create a new file in the current workspace"""
        try:
            if not self.current_workspace:
                app_logger.warning("No workspace open")
                return

            import tkinter as tk
            from tkinter import simpledialog

            # Create hidden root window
            root = tk.Tk()
            root.withdraw()

            # Ask for file name
            file_name = simpledialog.askstring("New File", "Enter file name:", parent=root)
            root.destroy()

            if file_name:
                file_path = Path(self.current_workspace) / file_name
                if not file_path.exists():
                    file_path.touch()
                    app_logger.info(f"Created file: {file_path}")
                    self.refresh_explorer()
                    # Open the new file
                    self.file_selected(str(file_path))
                else:
                    app_logger.warning(f"File already exists: {file_path}")

        except Exception as e:
            app_logger.exception(f"Failed to create new file: {e}")

    @slint.callback  # type: ignore
    def new_folder(self):
        """Create a new folder in the current workspace"""
        try:
            if not self.current_workspace:
                app_logger.warning("No workspace open")
                return

            import tkinter as tk
            from tkinter import simpledialog

            # Create hidden root window
            root = tk.Tk()
            root.withdraw()

            # Ask for folder name
            folder_name = simpledialog.askstring("New Folder", "Enter folder name:", parent=root)
            root.destroy()

            if folder_name:
                folder_path = Path(self.current_workspace) / folder_name
                if not folder_path.exists():
                    folder_path.mkdir()
                    app_logger.info(f"Created folder: {folder_path}")
                    self.refresh_explorer()
                else:
                    app_logger.warning(f"Folder already exists: {folder_path}")

        except Exception as e:
            app_logger.exception(f"Failed to create new folder: {e}")

    @slint.callback  # type: ignore
    def refresh_explorer(self):
        """Refresh the file explorer"""
        try:
            if self.current_workspace:
                files_list = self.load_files(self.current_workspace)
                self.files = slint.ListModel(files_list)
                app_logger.info("Explorer refreshed")
        except Exception as e:
            app_logger.exception(f"Failed to refresh explorer: {e}")

    @slint.callback  # type: ignore
    def collapse_folders(self):
        """Collapse all folders in the explorer"""
        try:
            # Get current files and keep only top-level items (level 0)
            current_files = list(self.files)
            top_level_files = []

            for item in current_files:
                if item.level == 0:
                    # Keep top-level items but mark folders as collapsed
                    if item.is_dir:
                        item.expanded = False
                    top_level_files.append(item)

            self.files = slint.ListModel(top_level_files)
            app_logger.info("Collapsed all folders")
        except Exception as e:
            app_logger.exception(f"Failed to collapse folders: {e}")

    @slint.callback  # type: ignore
    def open_welcome_page(self):
        """Open the welcome page in a new tab"""
        try:
            # Check if welcome page is already open
            editors_list = list(self.open_editors)
            for idx, editor in enumerate(editors_list):
                if editor.editor_type == "welcome":
                    # Welcome page already open, switch to it
                    self.active_editor_index = int(idx)
                    app_logger.info("Switched to existing welcome page")
                    return

            # Create new welcome tab
            new_tab = main_ui.EditorTab(
                name="欢迎",
                path="",  # No path for welcome page
                content="",  # No content needed
                is_modified=False,
                icon="👋",
                editor_type="welcome",
            )

            editors_list.append(new_tab)
            self.open_editors = slint.ListModel(editors_list)
            self.active_editor_index = int(len(editors_list) - 1)
            self.current_language_mode = "Welcome"
            self.active_markdown_blocks = slint.ListModel([])

            app_logger.info("Opened welcome page")

            # Trigger focus
            self.focus_trigger += 1

        except Exception as e:
            app_logger.exception(f"Failed to open welcome page: {e}")

    @slint.callback  # type: ignore
    def prepare_theme_palette(self):
        self.init_theme_items()
        app_logger.debug(f"self.theme_items:${list(self.theme_items)}")

    @slint.callback  # type: ignore
    def filter_theme_palette(self, filter_text: str):
        """Filter theme palette items"""
        try:
            if not filter_text:
                self.theme_items = slint.ListModel(self.all_theme_items)
                return

            filtered = []
            search_term = filter_text.lower()
            for item in self.all_theme_items:
                if search_term in item["label"].lower() or search_term in item["description"].lower():
                    filtered.append(item)

            self.theme_items = slint.ListModel(filtered)
        except Exception as e:
            app_logger.exception(f"Failed to filter theme palette: {e}")

    @slint.callback  # type: ignore
    def apply_theme(self, theme_code: str, permanent: bool = True):
        """Apply a theme

        Args:
            theme_name: Theme name ('light' or 'dark')
            permanent: If True, save as current theme. If False, just preview.
        """
        try:
            light_colors = self.get_theme_colors_for_slint(theme_code)
            # Set light theme
            self.current_theme = main_ui.AppThemeColors(**light_colors)

            if permanent:
                self.current_theme_code = theme_code
                self.save_theme_to_settings(theme_code)
                app_logger.info(f"已应用主题: {theme_code}")
        except Exception as e:
            app_logger.exception(f"Failed to apply theme: {e}")

    @slint.callback  # type: ignore
    def prepare_language_palette(self):
        self.init_language_items()
        app_logger.debug(f"self.language_items={list(self.language_items)}")

    @slint.callback  # type: ignore
    def filter_language_palette(self, filter_text: str):
        """Filter language palette items"""
        try:
            if not filter_text:
                self.language_items = slint.ListModel(self.all_language_items)
                return

            filtered = []
            search_term = filter_text.lower()
            for item in self.all_language_items:
                if search_term in item["label"].lower() or search_term in item["description"].lower():
                    filtered.append(item)

            self.language_items = slint.ListModel(filtered)
        except Exception as e:
            app_logger.exception(f"Failed to filter language palette: {e}")

    @slint.callback  # type: ignore
    def apply_language(self, lang_code: str, permanent: bool = True):
        """Apply a language

        Args:
            lang_code: Language code (e.g., 'zh_CN', 'en_US')
            permanent: If True, save as current language. If False, just preview.
        """
        print(f"apply_language: lang_code={lang_code}, permanent={permanent}")
        try:
            # Load language translations
            translations, translation_object = self.load_lang_config(lang_code)
            self.translations = translations
            self.translation_object = translation_object

            # Set language in Slint runtime
            print(f"self.translation_object is not None: {self.translation_object is not None}")
            if self.translation_object is not None:
                slint.init_translations(self.translation_object)
                app_logger.info(f"设置当前语言: {lang_code}")
            else:
                app_logger.warning(f"无法获取翻译对象: {lang_code}")

            if permanent:
                self.current_language_code = lang_code
                self.save_language_to_settings(lang_code)
                app_logger.info(f"已应用语言: {lang_code}")
        except Exception as e:
            app_logger.exception(f"Failed to apply language: {e}")

    @slint.callback  # type: ignore
    def prepare_command_palette(self):
        """Prepare command palette items"""
        try:
            plugin_commands = self.plugin_manager.get_all_commands_metadata()
            self.all_commands = self.get_all_commands(plugin_commands)
            self._update_command_palette_items(self.all_commands)
        except Exception as e:
            app_logger.exception(f"Failed to prepare command palette: {e}")

    @slint.callback  # type: ignore
    def filter_command_palette(self, filter_text: str):
        """Filter command palette items"""
        try:
            if not filter_text:
                self._update_command_palette_items(self.all_commands)
                return

            filtered = []
            search_term = filter_text.lower()
            for cmd in self.all_commands:
                if search_term in cmd["title"].lower() or search_term in cmd["id"].lower():
                    filtered.append(cmd)

            self._update_command_palette_items(filtered)
        except Exception as e:
            app_logger.exception(f"Failed to filter command palette: {e}")

    def _update_command_palette_items(self, commands):
        """Update the Slint model with commands"""
        items = []
        for cmd in commands:
            items.append({"label": cmd["title"], "description": cmd["id"], "code": cmd["id"]})
        self.command_palette_items = slint.ListModel(items)


def main():
    app_logger.info("应用程序启动")
    window = MainWindow()
    window.show()
    window.run()


if __name__ == "__main__":
    main()
