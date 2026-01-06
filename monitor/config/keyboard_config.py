import json
from typing import Dict, List

from common.config import Config
from common.logger import app_logger
from monitor.mixin.keyboard_mixin import KeyboardMixin


class KeyboardConfig(KeyboardMixin):
    def __init__(self):
        self.default_keybindings: List[Dict[str, str]] = []
        self.user_keybindings: List[Dict[str, str]] = []
        self.keybinding_map: Dict[str, Dict[str, str]] = {}
        self.command_map: Dict[str, List[str]] = {}
        self.load_keybindings()

    def get_command_for_key(self, key: str, when: str = "global") -> Dict[str, str]:
        """Get command for a specific key combination and context"""
        map_key = f"{key}@{when}"
        if map_key in self.keybinding_map:
            return self.keybinding_map[map_key]

        # Fallback to global context if specific context not found
        if when != "global":
            global_map_key = f"{key}@global"
            if global_map_key in self.keybinding_map:
                return self.keybinding_map[global_map_key]

        return {}

    def get_keys_for_command(self, command: str) -> List[str]:
        """Get all key combinations for a specific command"""
        return self.command_map.get(command, [])

    def update_keybinding(self, command: str, key: str, when: str = "global", description: str = ""):
        """Update or add a keybinding"""
        # Check if binding already exists
        updated = False
        for i, binding in enumerate(self.user_keybindings):
            if binding.get("command") == command and binding.get("when") == when:
                self.user_keybindings[i]["key"] = key
                if description:
                    self.user_keybindings[i]["description"] = description
                updated = True
                break

        # If not updated, add new binding
        if not updated:
            new_binding = {"command": command, "key": key, "when": when, "description": description}
            self.user_keybindings.append(new_binding)

        # Save user keybindings
        self.save_user_keybindings()

        # Rebuild maps
        self._build_keybinding_maps()

    def remove_keybinding(self, command: str, when: str = "global"):
        """Remove a keybinding"""
        self.user_keybindings = [
            binding
            for binding in self.user_keybindings
            if not (binding.get("command") == command and binding.get("when") == when)
        ]

        # Save user keybindings
        self.save_user_keybindings()

        # Rebuild maps
        self._build_keybinding_maps()

    def save_user_keybindings(self):
        """Save user keybindings to file"""
        user_path = Config.get_config_path("keybindings-user.json")
        try:
            data = {"keybindings": self.user_keybindings}
            with open(user_path, "w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            app_logger.info(f"成功保存用户快捷键配置: {len(self.user_keybindings)} 条")
        except Exception as e:
            app_logger.exception(f"保存用户快捷键配置失败: {e}")

    def reset_keybindings(self):
        """Reset all user keybindings to defaults"""
        self.user_keybindings = []
        self.save_user_keybindings()
        self._build_keybinding_maps()
        app_logger.info("重置快捷键配置为默认值")

    def get_all_keybindings(self) -> List[Dict[str, str]]:
        """Get all effective keybindings (defaults + user overrides)"""
        # Start with defaults
        all_bindings = []
        default_dict = {}

        for binding in self.default_keybindings:
            key = f"{binding.get('command')}@{binding.get('when', 'global')}"
            default_dict[key] = binding.copy()
            all_bindings.append(binding.copy())

        # Apply user overrides
        for user_binding in self.user_keybindings:
            key = f"{user_binding.get('command')}@{user_binding.get('when', 'global')}"
            if key in default_dict:
                # Update existing binding
                for i, binding in enumerate(all_bindings):
                    binding_key = f"{binding.get('command')}@{binding.get('when', 'global')}"
                    if binding_key == key:
                        all_bindings[i] = user_binding.copy()
                        break
            else:
                # Add new binding
                all_bindings.append(user_binding.copy())

        return all_bindings


# Global keyboard configuration instance
_keyboard_config = None


def get_keyboard_config() -> KeyboardConfig:
    """Get the global keyboard configuration instance"""
    global _keyboard_config
    if _keyboard_config is None:
        _keyboard_config = KeyboardConfig()
    return _keyboard_config


if __name__ == "__main__":
    # Test the keyboard configuration
    config = get_keyboard_config()

    print("All keybindings:")
    for binding in config.get_all_keybindings():
        print(f"  {binding['command']}: {binding['key']} ({binding['when']})")

    print("\nKeys for 'file.save':")
    for key in config.get_keys_for_command("file.save"):
        print(f"  {key}")

    print("\nCommand for 'Ctrl+S' in 'editorFocus':")
    command = config.get_command_for_key("Ctrl+S", "editorFocus")
    if command:
        print(f"  {command['command']} ({command['description']})")

    print("\nCommand for 'Ctrl+X' in 'editorFocus':")
    command = config.get_command_for_key("Ctrl+X", "editorFocus")
    if command:
        print(f"  {command['command']} ({command['description']})")
