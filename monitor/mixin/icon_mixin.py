from pathlib import Path


class IconMixin:
    def get_file_icon(self, name: str, is_dir: bool) -> str:
        """根据文件类型返回图标"""
        if is_dir:
            return "📁"

        # 获取文件扩展名
        ext = Path(name).suffix.lower()

        icon_map = {
            ".py": "🐍",
            ".slint": "🎨",
            ".js": "📜",
            ".jsx": "📜",
            ".ts": "📘",
            ".tsx": "📘",
            ".json": "📋",
            ".md": "📝",
            ".txt": "📄",
            ".html": "🌐",
            ".css": "🎨",
            ".xml": "📰",
            ".yml": "⚙️",
            ".yaml": "⚙️",
            ".toml": "⚙️",
            ".ini": "⚙️",
            ".cfg": "⚙️",
            ".sh": "🔧",
            ".bash": "🔧",
            ".rs": "🦀",
            ".go": "🐹",
            ".java": "☕",
            ".c": "⚡",
            ".cpp": "⚡",
            ".h": "⚡",
            ".png": "🖼️",
            ".jpg": "🖼️",
            ".jpeg": "🖼️",
            ".gif": "🖼️",
            ".svg": "🖼️",
            ".zip": "📦",
            ".tar": "📦",
            ".gz": "📦",
            ".pdf": "📕",
            ".exe": "⚙️",
            ".dll": "⚙️",
        }

        return icon_map.get(ext, "📄")
