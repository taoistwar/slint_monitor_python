import subprocess
from typing import Any, Dict, List, Optional

from pylspclient import JsonRpcEndpoint, LspClient, LspEndpoint
from pylspclient.lsp_pydantic_strcuts import (
    CompletionItem,
    Location,
    Position,
    ReferenceParams,
    TextDocumentItem,
    TextDocumentPositionParams,
)

from common.logger import app_logger


class LspClientWrapper:
    def __init__(self, language_id: str, server_command: List[str]):
        """
        初始化语言服务器客户端

        Args:
            language_id: 语言标识符
            server_command: 启动语言服务器的命令
        """
        self.language_id = language_id
        self.server_command = server_command
        self.process = None
        self.client: LspClient = None
        self.initialized = False
        self.document_uris = set()
        self.callbacks = {}

    def start(self) -> bool:
        """
        启动语言服务器

        Returns:
            bool: 是否成功启动
        """
        try:
            # 启动语言服务器进程
            self.process = subprocess.Popen(
                self.server_command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=False
            )

            # 创建JSON RPC端点
            json_rpc_endpoint = JsonRpcEndpoint(self.process.stdin, self.process.stdout)

            # 创建LSP端点，注册通知处理器
            notify_callbacks = {
                "textDocument/publishDiagnostics": lambda params: self._handle_diagnostics(params),
                "window/showMessage": lambda params: self._handle_show_message(params),
                "window/logMessage": lambda params: self._handle_log_message(params),
                "window/workDoneProgress/create": lambda params: self._handle_work_done_progress_create(params),
                "window/workDoneProgress/cancel": lambda params: self._handle_work_done_progress_cancel(params),
                "telemetry/event": lambda params: self._handle_telemetry_event(params),
                "textDocument/didSave": lambda params: self._handle_did_save(params),
                "workspace/applyEdit": lambda params: self._handle_apply_edit(params),
            }
            lsp_endpoint = LspEndpoint(json_rpc_endpoint, notify_callbacks=notify_callbacks, method_callbacks={})

            # 创建LSP客户端
            self.client = LspClient(lsp_endpoint)

            # LspClient不需要单独的run线程，LspEndpoint会处理消息循环

            # 发送初始化请求
            self.did_initialize()

            return True
        except Exception:
            app_logger.exception("启动语言服务器失败")
            return False

    def stop(self):
        """
        停止语言服务器
        """
        if self.process:
            self.process.kill()
            self.process = None
        self.initialized = False

    def did_initialize(self):
        """
        发送初始化请求
        """

        # 初始化参数
        process_id = None
        root_path = None
        root_uri = None
        initialization_options = None
        capabilities = {
            "textDocument": {
                "completion": {"completionItem": {"snippetSupport": True}},
                "hover": True,
                "signatureHelp": True,
                "definition": True,
                "references": True,
                "documentSymbol": True,
                "formatting": True,
            }
        }
        trace = "off"
        workspace_folders = None

        # 使用正确的参数顺序调用initialize方法
        self.client.initialize(
            process_id, root_path, root_uri, initialization_options, capabilities, trace, workspace_folders
        )
        self.initialized = True

    def _handle_diagnostics(self, params: Dict[str, Any]):
        """
        处理诊断信息

        Args:
            params: 诊断参数
        """
        uri = params.get("uri")
        diagnostics = params.get("diagnostics", [])

        if "diagnostics" in self.callbacks:
            self.callbacks["diagnostics"](uri, diagnostics)

    def _handle_show_message(self, params: Dict[str, Any]):
        """
        处理显示消息通知

        Args:
            params: 消息参数
        """
        message_type = params.get("type", 1)
        message = params.get("message", "")

        type_names = {1: "Error", 2: "Warning", 3: "Info", 4: "Log"}
        type_name = type_names.get(message_type, "Unknown")

        app_logger.info(f"[LSP {type_name}] {message}")

        if "show_message" in self.callbacks:
            self.callbacks["show_message"](message_type, message)

    def _handle_log_message(self, params: Dict[str, Any]):
        """
        处理日志消息通知

        Args:
            params: 日志参数
        """
        message_type = params.get("type", 3)
        message = params.get("message", "")

        type_names = {1: "Error", 2: "Warning", 3: "Info", 4: "Log"}
        type_name = type_names.get(message_type, "Unknown")

        if message_type == 1:
            app_logger.error(f"[LSP Log] {message}")
        elif message_type == 2:
            app_logger.warning(f"[LSP Log] {message}")
        else:
            app_logger.debug(f"[LSP Log] {message}")

    def _handle_work_done_progress_create(self, params: Dict[str, Any]):
        """
        处理工作进度创建通知

        Args:
            params: 进度参数
        """
        token = params.get("token")
        app_logger.debug(f"[LSP Progress] 创建进度: {token}")

    def _handle_work_done_progress_cancel(self, params: Dict[str, Any]):
        """
        处理工作进度取消通知

        Args:
            params: 进度参数
        """
        token = params.get("token")
        app_logger.debug(f"[LSP Progress] 取消进度: {token}")

    def _handle_telemetry_event(self, params: Dict[str, Any]):
        """
        处理遥测事件通知

        Args:
            params: 遥测参数
        """
        app_logger.debug(f"[LSP Telemetry] {params}")

    def _handle_did_save(self, params: Dict[str, Any]):
        """
        处理文件保存通知

        Args:
            params: 保存参数
        """
        uri = params.get("uri")
        text = params.get("text")
        app_logger.debug(f"[LSP] 文件已保存: {uri}")

    def _handle_apply_edit(self, params: Dict[str, Any]):
        """
        处理应用编辑通知

        Args:
            params: 编辑参数
        """
        edit = params.get("edit")
        app_logger.debug(f"[LSP] 应用编辑: {edit}")

    def did_open(self, file_path: str, content: str):
        """
        通知语言服务器文件已打开

        Args:
            file_path: 文件路径
            content: 文件内容
        """
        if not self.client or not self.initialized:
            return

        uri = f"file://{file_path}"
        self.document_uris.add(uri)

        text_document = TextDocumentItem(uri=uri, languageId=self.language_id, version=1, text=content)

        self.client.didOpen(text_document)

    def did_change(self, file_path: str, content: str, version: int):
        """
        通知语言服务器文件内容已更改

        Args:
            file_path: 文件路径
            content: 文件内容
            version: 文件版本
        """
        if not self.client or not self.initialized:
            return

        uri = f"file://{file_path}"
        if uri not in self.document_uris:
            return

        # 发送完整内容更改通知
        change = {"textDocument": {"uri": uri, "version": version}, "contentChanges": [{"text": content}]}

        self.client.text_document_did_change(change)

    def did_close(self, file_path: str):
        """
        通知语言服务器文件已关闭

        Args:
            file_path: 文件路径
        """
        if not self.client or not self.initialized:
            return

        uri = f"file://{file_path}"
        if uri in self.document_uris:
            self.document_uris.remove(uri)

            self.client.text_document_did_close({"textDocument": {"uri": uri}})

    def get_completions(self, file_path: str, line: int, col: int) -> Optional[List[CompletionItem]]:
        """
        获取代码补全建议

        Args:
            file_path: 文件路径
            line: 行号
            col: 列号

        Returns:
            Optional[List[CompletionItem]]: 补全建议列表
        """
        if not self.client or not self.initialized:
            return None

        uri = f"file://{file_path}"
        if uri not in self.document_uris:
            return None

        params = {"textDocument": {"uri": uri}, "position": {"line": line, "character": col}}

        response = self.client.text_document_completion(params)

        if response and isinstance(response, dict):
            if "items" in response:
                return response["items"]
            elif "isIncomplete" in response and "items" in response:
                return response["items"]

        return None

    def get_definition(self, file_path: str, line: int, col: int) -> Optional[List[Location]]:
        """
        获取定义位置

        Args:
            file_path: 文件路径
            line: 行号
            col: 列号

        Returns:
            Optional[List[Location]]: 定义位置列表
        """
        if not self.client or not self.initialized:
            return None

        uri = f"file://{file_path}"
        if uri not in self.document_uris:
            return None

        params = TextDocumentPositionParams(textDocument={"uri": uri}, position=Position(line=line, character=col))

        return self.client.text_document_definition(params)

    def get_references(self, file_path: str, line: int, col: int) -> Optional[List[Location]]:
        """
        获取引用位置

        Args:
            file_path: 文件路径
            line: 行号
            col: 列号

        Returns:
            Optional[List[Location]]: 引用位置列表
        """
        if not self.client or not self.initialized:
            return None

        uri = f"file://{file_path}"
        if uri not in self.document_uris:
            return None

        params = ReferenceParams(
            textDocument={"uri": uri}, position=Position(line=line, character=col), context={"includeDeclaration": True}
        )

        return self.client.text_document_references(params)

    def register_callback(self, event: str, callback):
        """
        注册回调函数

        Args:
            event: 事件名称
            callback: 回调函数
        """
        self.callbacks[event] = callback

    def get_diagnostics(self, file_path: str) -> Optional[List[Dict[str, Any]]]:
        """
        获取诊断信息

        Args:
            file_path: 文件路径

        Returns:
            Optional[List[Dict[str, Any]]]: 诊断信息列表
        """
        if not self.client or not self.initialized:
            return None

        uri = f"file://{file_path}"
        if uri not in self.document_uris:
            return None

        params = {"textDocument": {"uri": uri}}
        response = self.client.text_document_diagnostic(params)

        if response and isinstance(response, dict):
            if "items" in response:
                return response["items"]

        return None

    def get_hover(self, file_path: str, line: int, col: int) -> Optional[Dict[str, Any]]:
        """
        获取悬停信息

        Args:
            file_path: 文件路径
            line: 行号
            col: 列号

        Returns:
            Optional[Dict[str, Any]]: 悬停信息
        """
        if not self.client or not self.initialized:
            return None

        uri = f"file://{file_path}"
        if uri not in self.document_uris:
            return None

        params = {"textDocument": {"uri": uri}, "position": {"line": line, "character": col}}
        response = self.client.text_document_hover(params)

        if response:
            return response

        return None
