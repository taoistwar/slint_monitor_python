import json
from os import path

import slint

from common.config import Config
from common.logger import app_logger
from monitor.config.keyboard_config import get_keyboard_config
from monitor.config.settings_config import get_settings_config


def load_user_layer_config(self):
    """Load editor configuration from settings.json"""

    settings_path = Config.get_config_path("settings.json")

    # Default config structure
    default_config = {"default": "text", "mappings": {}, "language_modes": {}}

    try:
        if settings_path.exists():
            with open(settings_path, "r", encoding="utf-8") as f:
                settings = json.load(f)

            editor_cfg = settings.get("editor")
            if isinstance(editor_cfg, dict):
                if "default" not in editor_cfg:
                    editor_cfg["default"] = default_config["default"]
                if "mappings" not in editor_cfg:
                    editor_cfg["mappings"] = default_config["mappings"]
                if "language_modes" not in editor_cfg:
                    editor_cfg["language_modes"] = default_config["language_modes"]
                return editor_cfg

            app_logger.warning("settings.json 中缺少 editor 配置，使用默认值")
    except Exception as e:
        app_logger.exception(f"Failed to load editor config from settings.json: {e}")

    # Fallback to hard-coded defaults
    return default_config


# 初始化日志记录器
app_logger.info("Welcome 应用程序启动")


# 注册语言文件路径
lang_dir = Config.get_config_path("lang")

# 加载主界面
main_ui = slint.load_file(
    path.join(Config.get_project_path(), "ui", "main.slint"),
    library_paths={"material": path.join(Config.get_project_path(), "material-1.0", "material.slint")},
    translation_domain="monitor",
)


settings_config = get_settings_config()
keyboard_config = get_keyboard_config()
