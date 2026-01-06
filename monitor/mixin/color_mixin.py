from pathlib import Path

import slint


class ColorMixin:
    def get_file_color(self, name: str, is_dir: bool):
        """根据文件类型返回颜色"""
        if is_dir:
            # 文件夹颜色: #dcb67a
            return slint.Color({"red": 220, "green": 182, "blue": 122, "alpha": 255})

        ext = Path(name).suffix.lower()

        # 颜色映射 (RGB格式)
        color_map = {
            ".py": {"red": 55, "green": 118, "blue": 171, "alpha": 255},  # #3776ab
            ".slint": {"red": 0, "green": 212, "blue": 255, "alpha": 255},  # #00d4ff
            ".js": {"red": 247, "green": 223, "blue": 30, "alpha": 255},  # #f7df1e
            ".jsx": {"red": 247, "green": 223, "blue": 30, "alpha": 255},
            ".ts": {"red": 49, "green": 120, "blue": 198, "alpha": 255},  # #3178c6
            ".tsx": {"red": 49, "green": 120, "blue": 198, "alpha": 255},
            ".json": {"red": 203, "green": 203, "blue": 65, "alpha": 255},  # #cbcb41
            ".md": {"red": 81, "green": 154, "blue": 186, "alpha": 255},  # #519aba
            ".html": {"red": 227, "green": 76, "blue": 38, "alpha": 255},  # #e34c26
            ".css": {"red": 86, "green": 61, "blue": 124, "alpha": 255},  # #563d7c
            ".rs": {"red": 222, "green": 165, "blue": 132, "alpha": 255},  # #dea584
            ".go": {"red": 0, "green": 173, "blue": 216, "alpha": 255},  # #00add8
            ".java": {"red": 176, "green": 114, "blue": 25, "alpha": 255},  # #b07219
        }

        return slint.Color(color_map.get(ext, {"red": 204, "green": 204, "blue": 204, "alpha": 255}))
