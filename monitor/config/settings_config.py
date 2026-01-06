import json

from common.config import Config
from common.logger import app_logger


class SettingsConfig:
    def __init__(self):
        settings_path = Config.get_config_path("settings-system.json")
        self.system_config = self.load_settings_config(settings_path)

    def get(self, key: str) -> any:
        if key not in self.system_config:
            raise Exception(f"Key {key} not found in settings-system.json")
        return self.system_config.get(key)

    def mappings(self):
        return self.system_config.get("editor.mappings", {})

    def current_language_code(self):
        return self.system_config.get("language.current", "zh_CN")

    def current_theme_code(self):
        return self.system_config.get("theme.current", "light")

    def language_modes(self):
        return self.system_config.get("editor.language_modes", {})

    def editor_default(self):
        return self.system_config.get("editor.default", "text")

    def load_settings_config(self, settings_path):
        """Load settings configuration from {settings_path}"""

        app_logger.info(f"Loading settings configuration from {settings_path}")

        default_cfg = {
            "editor.default": "text",
            "editor.mappings": {},
            "editor.language_modes": {},
            "theme.current": "dark",
            "language.currnet": "zh_CN",
        }
        try:
            if settings_path.exists():
                with open(settings_path, "r", encoding="utf-8") as f:
                    settings = json.load(f)

                systems_cfg = {}

                editor_cfg = settings.get("editor")
                if isinstance(editor_cfg, dict):
                    systems_cfg["editor.default"] = editor_cfg.get("default", default_cfg["editor.default"])
                    systems_cfg["editor.mappings"] = editor_cfg.get("mappings", default_cfg["editor.mappings"])
                    systems_cfg["editor.language_modes"] = editor_cfg.get(
                        "language_modes", default_cfg["editor.language_modes"]
                    )
                theme_cfg = settings.get("theme")
                if isinstance(theme_cfg, dict):
                    systems_cfg["theme.current"] = theme_cfg.get("current", default_cfg["theme.current"])

                language_cfg = settings.get("language")
                if isinstance(language_cfg, dict):
                    systems_cfg["language.current"] = language_cfg.get("language", default_cfg["language.currnet"])
                return systems_cfg
        except Exception:
            app_logger.exception(f"Failed to load editor config from {settings_path}")

        # Fallback to hard-coded defaults
        return default_cfg


# Global settings-system.json   configuration instance
_settings_config = None


def get_settings_config() -> SettingsConfig:
    """Get the global settings-system.json configuration instance"""
    global _settings_config
    if _settings_config is None:
        _settings_config = SettingsConfig()
    return _settings_config
