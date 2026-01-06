from pathlib import Path
from typing import Any, Dict, List, Optional

from common.logger import app_logger
from monitor.completion.auto_completion import completion_manager
from monitor.lsp import LspClientWrapper, LspManager
from monitor.mixin.editor_mixin import EditorMixin
from monitor.mixin.notification_mixin import NotificationMixin
from monitor.syntax.syntax_highlighter import SyntaxHighlighterFactory


class LanguageSupportMixin(EditorMixin, NotificationMixin):
    """
    语言支持混入类，集成LSP、语法高亮和自动补全功能
    """

    def __init__(self):
        # 初始化语法高亮工厂
        self.syntax_highlighter_factory = SyntaxHighlighterFactory()

        # 初始化LSP管理器
        self.lsp_manager = LspManager()

        # 初始化补全管理器（已全局创建）
        self.completion_manager = completion_manager

        # 设置LSP客户端到补全管理器
        self.completion_manager.set_lsp_client(self.lsp_manager)

        # 语言服务器客户端映射
        self.language_servers: Dict[str, LspClientWrapper] = {}

        app_logger.info("语言支持混入类初始化完成")

    def initialize_language_support(self, open_editors=None):
        """
        初始化语言支持功能

        Args:
            open_editors: 已打开的编辑器列表，在组合模式下需要从外部传入
        """
        # 为已打开的文件启动相应的语言服务器
        if open_editors:
            for editor in open_editors:
                file_path = editor.file_path
                language_mode = editor.language_mode.lower()

                if language_mode not in self.language_servers:
                    # 启动语言服务器
                    self.start_language_server(file_path, language_mode)

    def start_language_server(self, file_path: str, language_mode: str) -> Optional[LspClientWrapper]:
        """
        为指定文件和语言模式启动语言服务器

        Args:
            file_path: 文件路径
            language_mode: 语言模式

        Returns:
            LanguageServerClient: 语言服务器客户端实例，或None如果启动失败
        """
        try:
            # 检查语言服务器是否已启动
            if language_mode in self.language_servers:
                return self.language_servers[language_mode]

            # 获取文件扩展名
            ext = Path(file_path).suffix.lower()

            # 获取或创建语言服务器客户端
            client = self.lsp_manager.get_client(language_mode)

            if client:
                self.language_servers[language_mode] = client

                # 注册LSP消息回调
                client.register_callback("show_message", self._handle_lsp_show_message)
                client.register_callback("diagnostics", self._handle_lsp_diagnostics)

                # 打开文件
                with open(file_path, "r", encoding="utf-8") as f:
                    content = f.read()

                client.did_open(f"file://{file_path}", content)

                app_logger.info(f"为文件 {file_path} 启动 {language_mode} 语言服务器成功")
                return client
            else:
                raise Exception(f"无法为 {language_mode} 启动语言服务器")

        except Exception as e:
            app_logger.exception(f"启动语言服务器失败: {e}")
            return None

    def stop_language_server(self, language_mode: str):
        """
        停止指定语言模式的语言服务器

        Args:
            language_mode: 语言模式
        """
        if language_mode in self.language_servers:
            client = self.language_servers[language_mode]
            client.stop()
            del self.language_servers[language_mode]
            app_logger.info(f"停止 {language_mode} 语言服务器成功")

    def stop_all_language_servers(self):
        """
        停止所有语言服务器
        """
        for language_mode in list(self.language_servers.keys()):
            self.stop_language_server(language_mode)

    def get_syntax_highlighter(self, language_mode: str):
        """
        获取指定语言模式的语法高亮器

        Args:
            language_mode: 语言模式

        Returns:
            SyntaxHighlighter: 语法高亮器实例
        """
        return self.syntax_highlighter_factory.get_highlighter(language_mode)

    def apply_syntax_highlighting(self, content: str, language_mode: str) -> str:
        """
        应用语法高亮到内容

        Args:
            content: 要高亮的内容
            language_mode: 语言模式

        Returns:
            str: 高亮后的内容
        """
        try:
            highlighter = self.get_syntax_highlighter(language_mode)

            if highlighter and hasattr(highlighter, "tokenize"):
                # 获取语法标记
                tokens = highlighter.tokenize(content)

                # 简单返回原始内容，因为高亮可能需要编辑器特定的处理
                # 实际的高亮实现可能需要在编辑器端完成
                return content

        except Exception as e:
            app_logger.error(f"应用语法高亮失败: {e}")
            return content

        # 如果没有高亮器或没有tokenize方法，返回原始内容
        return content

    def get_completions(self, editor: Any, position: tuple) -> List[Any]:
        """
        获取当前位置的补全项

        Args:
            editor: 编辑器实例
            position: 光标位置 (line, col)

        Returns:
            List[Any]: 补全项列表
        """
        try:
            # 获取文件内容
            content = editor.text_content

            # 获取语言模式
            language_mode = editor.language_mode.lower()

            # 构建补全上下文
            context = {
                "content": content,
                "position": position,
                "language_id": language_mode,
                "file_path": editor.file_path,
            }

            # 获取补全项
            return self.completion_manager.get_completions(context)

        except Exception as e:
            app_logger.error(f"获取补全项失败: {e}")
            return []

    def insert_completion(self, editor: Any, completion_item: Any, position: tuple):
        """
        插入补全项到编辑器

        Args:
            editor: 编辑器实例
            completion_item: 补全项
            position: 光标位置 (line, col)
        """
        try:
            # 获取当前行
            lines = editor.text_content.split("\n")
            if position[0] >= len(lines):
                return

            current_line = lines[position[0]]

            # 获取当前单词
            word = ""
            for char in reversed(current_line[: position[1]]):
                if char.isalnum() or char in "_(":
                    word = char + word
                else:
                    break

            # 计算插入位置
            insert_pos = position[1] - len(word)

            # 构建新行
            new_line = current_line[:insert_pos] + completion_item.insert_text + current_line[position[1] :]

            # 更新行
            lines[position[0]] = new_line

            # 更新编辑器内容
            editor.text_content = "\n".join(lines)

            app_logger.info(f"插入补全项: {completion_item.label}")

        except Exception as e:
            app_logger.error(f"插入补全项失败: {e}")

    def on_file_opened(self, editor: Any):
        """
        文件打开时的回调

        Args:
            editor: 编辑器实例
        """
        try:
            # 启动语言服务器
            self.start_language_server(editor.file_path, editor.language_mode.lower())

            # 应用语法高亮
            highlighted_content = self.apply_syntax_highlighting(editor.text_content, editor.language_mode.lower())
            editor.text_content = highlighted_content

        except Exception as e:
            app_logger.exception(f"文件打开处理失败: {e}")

    def on_file_saved(self, editor: Any):
        """
        文件保存时的回调

        Args:
            editor: 编辑器实例
        """
        file_path = editor.file_path
        language_mode = editor.language_mode.lower()
        content = editor.text_content

        # 通知语言服务器文件已保存
        if language_mode in self.language_servers:
            client = self.language_servers[language_mode]
            client.did_save_file(file_path)

    def did_file_changed(self, editor: Any, content: str):
        """
        文件内容变化时的回调

        Args:
            editor: 编辑器实例
            content: 新的文件内容
        """
        file_path = editor.file_path
        language_mode = editor.language_mode.lower()

        # 应用语法高亮
        self.apply_syntax_highlighting(editor, content)

        # 通知语言服务器文件内容已变化
        if language_mode in self.language_servers:
            client: LspClientWrapper | None = self.language_servers[language_mode]
            if client:
                client.did_change(file_path, content)

    def did_close_file(self, file_path: Any):
        """
        文件关闭时的回调

        Args:
            file_path: 文件路径（可能是字符串或PyStruct对象）
        """
        try:
            # 处理PyStruct对象，确保file_path是字符串
            if hasattr(file_path, "__str__"):
                file_path_str = str(file_path)
            elif isinstance(file_path, str):
                file_path_str = file_path
            else:
                app_logger.warning(f"无法处理file_path类型: {type(file_path)}")
                return

            # 检查是否为有效路径
            if not file_path_str or file_path_str == "None" or not file_path_str.strip():
                app_logger.debug("file_path为空，跳过语言服务器通知")
                return

            language_mode = self.get_language_mode(file_path_str).lower()

            # 通知语言服务器文件已关闭
            if language_mode in self.language_servers:
                client: LspClientWrapper | None = self.language_servers[language_mode]
                if client:
                    client.did_close(file_path_str)
                    app_logger.info(f"已通知语言服务器关闭文件: {file_path_str}")

        except Exception as e:
            app_logger.exception(f"处理文件关闭回调失败: {e}")

    def get_definition(self, editor: Any, position: tuple):
        """
        获取定义位置

        Args:
            editor: 编辑器实例
            position: 光标位置 (line, col)

        Returns:
            Dict[str, Any]: 定义位置信息
        """
        file_path = editor.file_path
        language_mode = editor.language_mode.lower()

        if language_mode in self.language_servers:
            client = self.language_servers[language_mode]
            return client.get_definition(file_path, position[0], position[1])

        return None

    def get_references(self, editor: Any, position: tuple):
        """
        获取引用位置

        Args:
            editor: 编辑器实例
            position: 光标位置 (line, col)

        Returns:
            List[Dict[str, Any]]: 引用位置列表
        """
        file_path = editor.file_path
        language_mode = editor.language_mode.lower()

        if language_mode in self.language_servers:
            client = self.language_servers[language_mode]
            return client.get_references(file_path, position[0], position[1])

        return []

    def get_hover_info(self, editor: Any, position: tuple):
        """
        获取悬停信息

        Args:
            editor: 编辑器实例
            position: 光标位置 (line, col)

        Returns:
            Dict[str, Any]: 悬停信息
        """
        file_path = editor.file_path
        language_mode = editor.language_mode.lower()

        if language_mode in self.language_servers:
            client = self.language_servers[language_mode]
            return client.get_hover(file_path, position[0], position[1])

        return None

    def _handle_lsp_show_message(self, message_type: int, message: str):
        """
        处理LSP显示消息通知

        Args:
            message_type: 消息类型 (1=Error, 2=Warning, 3=Info, 4=Log)
            message: 消息内容
        """
        try:
            # LSP消息类型映射到UI通知类型
            # LSP: 1=Error, 2=Warning, 3=Info, 4=Log
            # UI: 0=info, 1=warning, 2=error, 3=success
            lsp_to_ui_type = {1: 2, 2: 1, 3: 0, 4: 0}
            ui_notification_type = lsp_to_ui_type.get(message_type, 0)

            # 调用UI通知显示
            if hasattr(self, "show_notification"):
                self.show_notification(f"[LSP] {message}", ui_notification_type)
                app_logger.info(f"LSP消息已显示到UI: 类型={message_type}, 消息={message}")
            else:
                app_logger.warning("无法显示LSP消息：show_notification方法不存在")

        except Exception as e:
            app_logger.exception(f"处理LSP显示消息失败: {e}")

    def _handle_lsp_diagnostics(self, uri: str, diagnostics: List[Dict[str, Any]]):
        """
        处理LSP诊断信息

        Args:
            uri: 文件URI
            diagnostics: 诊断信息列表
        """
        try:
            if not diagnostics:
                return

            # 统计诊断信息
            error_count = sum(1 for d in diagnostics if d.get("severity") == 1)
            warning_count = sum(1 for d in diagnostics if d.get("severity") == 2)

            if error_count > 0 or warning_count > 0:
                message_parts = []
                if error_count > 0:
                    message_parts.append(f"{error_count}个错误")
                if warning_count > 0:
                    message_parts.append(f"{warning_count}个警告")

                message = f"文件 {uri} 发现: {', '.join(message_parts)}"
                notification_type = 2 if error_count > 0 else 1

                # 调用UI通知显示
                if hasattr(self, "show_notification"):
                    self.show_notification(f"[LSP诊断] {message}", notification_type)
                    app_logger.info(f"LSP诊断信息已显示到UI: {message}")

        except Exception as e:
            app_logger.exception(f"处理LSP诊断信息失败: {e}")
