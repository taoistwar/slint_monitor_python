from typing import Dict, Optional

from common.config import Config
from monitor.lsp.lsp_client import LspClientWrapper


class LspManager:
    """
    LSP管理器，负责管理不同语言的语言服务器客户端
    """

    def __init__(self):
        self.clients: Dict[str, LspClientWrapper] = {}
        sqls = Config.get_project_path("libs", "sqls.exe")
        self.language_servers = {
            "python": ["pylsp"],
            "javascript": ["typescript-language-server", "--stdio"],
            "typescript": ["typescript-language-server", "--stdio"],
            "java": ["jdtls"],
            "cpp": ["clangd"],
            "sql": [sqls],
            # 可以添加更多语言服务器配置
        }

    def get_client(self, language_id: str) -> Optional[LspClientWrapper]:
        """
        获取或创建语言服务器客户端

        Args:
            language_id: 语言标识符

        Returns:
            Optional[LspClientWrapper]: 语言服务器客户端
        """
        language_id = language_id.lower()
        if language_id in self.clients:
            return self.clients[language_id]

        # 检查是否有配置的语言服务器
        if language_id not in self.language_servers:
            return None

        # 创建新的语言服务器客户端
        server_command = self.language_servers[language_id]
        client = LspClientWrapper(language_id, server_command)

        if client.start():
            self.clients[language_id] = client
            return client

        return None

    def close_client(self, language_id: str):
        """
        关闭语言服务器客户端

        Args:
            language_id: 语言标识符
        """
        if language_id in self.clients:
            self.clients[language_id].stop()
            del self.clients[language_id]

    def close_all(self):
        """
        关闭所有语言服务器客户端
        """
        for language_id in list(self.clients.keys()):
            self.close_client(language_id)

    def register_callback(self, language_id: str, event: str, callback):
        """
        注册回调函数

        Args:
            language_id: 语言标识符
            event: 事件名称
            callback: 回调函数
        """
        client = self.get_client(language_id)
        if client:
            client.register_callback(event, callback)


# 创建全局LSP管理器实例
lsp_manager = LspManager()
