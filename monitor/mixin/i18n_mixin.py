import json
from pathlib import Path

import polib

from common.config import Config
from common.logger import app_logger


class I18nMixin:
    def load_lang_config(self, lang_code: str = "zh_CN") -> tuple:
        """Load language configuration using gettext

        Args:
            lang_code: Language code, e.g. 'zh_CN', 'en_US', 'ja_JP'

        Returns:
            Tuple containing (translations_dict, translation_object)
            - translations_dict: Dictionary containing language translations
            - translation_object: gettext.GNUTranslations object or None
        """
        try:
            # Set up language directory
            lang_dir = Path(Config.get_config_path("lang"))

            # Function to parse .po file using polib
            def parse_po_file(po_path):
                translations = {}
                try:
                    # Load the po file using polib
                    po = polib.pofile(str(po_path))

                    # Extract translations
                    for entry in po:
                        if entry.msgid:
                            # Use msgstr if available, otherwise fall back to msgid
                            translations[entry.msgid] = entry.msgstr or entry.msgid
                except Exception as e:
                    app_logger.exception(f"Error parsing {po_path}: {e}")
                    # Fallback to empty dictionary if parsing fails
                    translations = {}

                return translations

            # Load translations from .po files
            translations_dict = {}

            # First, load the base Chinese translations as fallback
            base_po_path = lang_dir / "zh_CN.po"
            if base_po_path.exists():
                base_translations = parse_po_file(base_po_path)
                translations_dict.update(base_translations)
            else:
                app_logger.exception(f"Base language file not found: {base_po_path}")
                return {"language_name": "简体中文"}, None

            # Now load the target language if it's different from Chinese
            if lang_code != "zh_CN":
                target_po_path = lang_dir / f"{lang_code}.po"
                if target_po_path.exists():
                    target_translations = parse_po_file(target_po_path)
                    # Update translations_dict with target language translations
                    translations_dict.update(target_translations)
                else:
                    app_logger.warning(
                        f"Target language file not found: {target_po_path}, using base Chinese translations"
                    )

            # Create a custom translation function that uses our loaded translations
            def custom_gettext(message_id):
                # Try to find the translation in our translations_dict
                return translations_dict.get(message_id, message_id)

            # Create a simple translation object that Slint can use
            class CustomTranslation:
                def __init__(self, gettext_func):
                    self._gettext = gettext_func

                def gettext(self, message_id):
                    return self._gettext(message_id)

                def ugettext(self, message_id):
                    return self._gettext(message_id)

                def lgettext(self, message_id):
                    return self._gettext(message_id)

                def dgettext(self, domain, message_id):
                    return self._gettext(message_id)

                def ldgettext(self, domain, message_id):
                    return self._gettext(message_id)

                def dugettext(self, domain, message_id):
                    return self._gettext(message_id)

                def pgettext(self, context, message_id):
                    # For simplicity, just use the message_id directly
                    return self._gettext(message_id)

                def npgettext(self, context, message_id, plural_message_id, n):
                    # For simplicity, just use the message_id directly
                    return self._gettext(message_id)

            translation_object = CustomTranslation(custom_gettext)

            # For UI compatibility, we need to return flattened dictionary
            app_logger.info(f"成功加载语言配置 (PO): {lang_code}")
            return translations_dict, translation_object
        except Exception as e:
            app_logger.exception(f"加载语言配置失败: {e}")
            # Return minimal fallback
            return {"language_name": "简体中文"}, None

    def get_supported_languages(self) -> list:
        """Get list of supported languages

        Returns:
            List of dictionaries containing language code and name
        """
        lang_dir = Path(Config.get_config_path("lang"))

        languages = []

        if lang_dir.exists():
            # Look for .po files
            for file_path in lang_dir.glob("*.po"):
                lang_code = file_path.stem
                try:
                    # Extract language name from .po file
                    with open(file_path, "r", encoding="utf-8") as f:
                        content = f.read()
                        # Simple extraction of Language-Team or Language field
                        if "Language-Team:" in content:
                            # Extract language name from Language-Team field
                            start = content.find("Language-Team:") + len("Language-Team:")
                            end = content.find("\\n", start)
                            if end == -1:
                                end = len(content)
                            lang_name = content[start:end].strip().split("<")[0].strip()
                        elif "Language:" in content:
                            # Extract language name from Language field
                            start = content.find("Language:") + len("Language:")
                            end = content.find("\\n", start)
                            if end == -1:
                                end = len(content)
                            lang_code_field = content[start:end].strip()
                            # Map common language codes to names
                            lang_names = {"zh_CN": "简体中文", "en_US": "English", "ja_JP": "日本語"}
                            lang_name = lang_names.get(lang_code_field, lang_code_field)
                        else:
                            # Fallback to file stem
                            lang_names = {"zh_CN": "简体中文", "en_US": "English", "ja_JP": "日本語"}
                            lang_name = lang_names.get(lang_code, lang_code)

                        languages.append({"code": lang_code, "name": lang_name})
                except Exception as e:
                    app_logger.exception(f"读取语言文件失败 {file_path}: {e}")

        # Ensure we have at least the default language
        if not languages:
            languages.append({"code": "zh_CN", "name": "简体中文"})

        return languages

    def save_language_to_settings(self, lang_code: str):
        """Save language preference to settings-system.json

        Args:
            lang_code: Language code to save
        """
        settings_path = Config.get_config_path("settings-system.json")

        try:
            # Load current settings
            settings = {}
            if settings_path.exists():
                with open(settings_path, "r", encoding="utf-8") as f:
                    settings = json.load(f)

            # Update language setting
            if "language" not in settings:
                settings["language"] = {}
            settings["language"]["current"] = lang_code

            # Save back to file
            with open(settings_path, "w", encoding="utf-8") as f:
                json.dump(settings, f, ensure_ascii=False, indent=2)

            app_logger.info(f"语言配置已保存到设置文件: {lang_code}")
        except Exception as e:
            app_logger.exception(f"保存语言配置到设置文件失败: {e}")


if __name__ == "__main__":
    # Test the functions
    i18nMixin = I18nMixin()
    translations = i18nMixin.load_lang_config("zh_CN")
    print("Chinese translations loaded:", len(translations))

    languages = i18nMixin.get_supported_languages()
    print("Supported languages:", languages)
