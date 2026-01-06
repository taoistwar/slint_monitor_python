import json
import os
from pathlib import Path

import slint

from common.config import Config
from common.logger import app_logger


class ThemeMixin:
    def save_theme_to_settings(self, theme_name: str):
        """Save theme preference to settings-system.json

        Args:
            theme_name: Theme name to save ('light' or 'dark')
        """
        settings_path = Path(Config.get_config_path("settings-system.json"))

        try:
            # Load current settings
            settings = {}
            if settings_path.exists():
                with open(settings_path, "r", encoding="utf-8") as f:
                    settings = json.load(f)

            # Update theme
            if "theme" not in settings:
                settings["theme"] = {}
            settings["theme"]["current"] = theme_name

            # Save back to file
            with open(settings_path, "w", encoding="utf-8") as f:
                json.dump(settings, f, indent=2, ensure_ascii=False)

            app_logger.info(f"主题已保存到配置文件: {theme_name}")
            return True
        except Exception as e:
            app_logger.exception(f"保存主题配置失败: {e}")
            return False

    def load_theme_config(self, theme_code: str = "light") -> dict:
        """Load theme configuration from JSON file

        Args:
            theme_code: Theme code, either 'light' or 'dark'

        Returns:
            Dictionary containing theme colors
        """
        theme_path = Path(os.path.join(Config.get_config_path("theme"), f"{theme_code}.json"))

        # Default fallback colors (light theme)
        default_colors = {
            "window_background": "#ffffff",
            "editor_background": "#ffffff",
            "panel_background": "#f3f3f3",
            "sidebar_background": "#f3f3f3",
            "sidebar_header_foreground": "#616161",
            "activitybar_background": "#f3f3f3",
            "activitybar_active_background": "#e5e5e5",
            "activitybar_icon_active": "#007acc",
            "activitybar_icon_inactive": "#616161",
            "statusbar_background": "#007acc",
            "statusbar_foreground": "#ffffff",
            "splitter_background": "#e5e5e5",
            "splitter_hover_background": "#007acc",
            "tab_active_background": "#ffffff",
            "tab_inactive_background": "#f3f3f3",
            "tab_border": "#dddddd",
            "tab_active_foreground": "#333333",
            "tab_inactive_foreground": "#616161",
            "tab_close_hover_background": "#e5e5e5",
            "tab_close_icon_foreground": "#333333",
            "text_normal": "#333333",
            "text_muted": "#616161",
            "text_extra_muted": "#999999",
            "text_placeholder": "#a0a0a0",
            "divider": "#e5e5e5",
            "search_input_background": "#ffffff",
            "search_input_border": "#c4c4c4",
            "search_input_placeholder": "#a0a0a0",
            "search_option_checked_background": "#007acc",
            "search_option_checked_foreground": "#ffffff",
            "search_option_foreground": "#333333",
        }

        try:
            if theme_path.exists():
                with open(theme_path, "r", encoding="utf-8") as f:
                    colors = json.load(f)
                    app_logger.info(f"成功加载主题配置: {theme_code}")
                    return colors
            else:
                app_logger.warning(f"主题配置文件不存在: {theme_path}, 使用默认值")
        except Exception as e:
            app_logger.exception(f"加载主题配置失败: {e}, 使用默认值")

        return default_colors

    def hex_to_slint_color(self, hex_color: str) -> slint.Color:
        """Convert hex color string to Slint Color object

        Args:
            hex_color: Hex color string like "#ffffff" or "#fff"

        Returns:
            Slint Color object
        """
        hex_color = hex_color.lstrip("#")

        # Handle short form (#fff -> #ffffff)
        if len(hex_color) == 3:
            hex_color = "".join([c * 2 for c in hex_color])

        r = int(hex_color[0:2], 16)
        g = int(hex_color[2:4], 16)
        b = int(hex_color[4:6], 16)

        return slint.Color({"red": r, "green": g, "blue": b, "alpha": 255})

    def get_theme_colors_for_slint(self, theme_code: str = "light") -> dict:
        """Get theme colors as Slint Color objects

        Args:
            theme_code: Theme code, either 'light' or 'dark'

        Returns:
            Dictionary with Slint Color objects
        """
        colors = self.load_theme_config(theme_code)
        slint_colors = {}

        for key, hex_value in colors.items():
            slint_colors[key] = self.hex_to_slint_color(hex_value)

        return slint_colors
