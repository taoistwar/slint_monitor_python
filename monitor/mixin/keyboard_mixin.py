import json
from typing import Dict, List, Tuple

from common.config import Config
from common.logger import app_logger

SHIFT_KEY = "\x10"
ALT_KEY = "\x12"
SHIFT_RIGHT_KEY = "\x15"
CTRL_KEY = "\x11"
CTRL_RIGHT_KEY = "\x16"
WIN_KEY = "\x17"
WIN_RIGHT_KEY = "\x18"
CONTEXT = "\uf735"
UP_ARROW = "\uf700"
DOWN_ARROW = "\uf701"
LEFT_ARROW = "\uf702"
RIGHT_ARROW = "\uf703"


class KeyboardMixin:
    def process_key_str(self, key: str) -> list[str]:
        arr = key.split("+")
        return self.process_key_arr(arr)

    def process_key_arr(self, arr: list[str]) -> list[str]:
        items = [x.upper() for x in arr]
        return "+".join(items)

    def check_is_f1_to_f12(self, key_char: str) -> bool:
        return key_char in [
            "\uf704",
            "\uf705",
            "\uf706",
            "\uf707",
            "\uf708",
            "\uf709",
            "\uf70a",
            "\uf70b",
            "\uf70c",
            "\uf70d",
            "\uf70e",
            "\uf70f",
        ]

    def when_f1_to_f12_into_text(self, key_char: str) -> str:
        switch = {
            "\uf704": "F1",
            "\uf705": "F2",
            "\uf706": "F3",
            "\uf707": "F4",
            "\uf708": "F5",
            "\uf709": "F6",
            "\uf70a": "F7",
            "\uf70b": "F8",
            "\uf70c": "F9",
            "\uf70d": "F10",
            "\uf70e": "F11",
            "\uf70f": "F12",
        }
        f = switch.get(key_char, None)
        if f is not None:
            return f
        return key_char

    def gen_key_str(self, key_char: str, modifiers, repeat: bool, modifiers_list: list[str] = []) -> str | None:
        if key_char == "" or key_char is None:
            return None

        is_f1_to_f12 = self.check_is_f1_to_f12(key_char)
        if is_f1_to_f12:
            key_char = self.when_f1_to_f12_into_text(key_char)

        # Handle Space key
        if key_char == " ":
            key_char = "SPACE"

        if modifiers_list is None or len(modifiers_list) == 0:
            modifiers_list = self.gen_modifiers_list(key_char, modifiers, repeat)

        if key_char == UP_ARROW:
            modifiers_list.append("↑")
        if key_char == DOWN_ARROW:
            modifiers_list.append("↓")
        if key_char == LEFT_ARROW:
            modifiers_list.append("←")
        if key_char == RIGHT_ARROW:
            modifiers_list.append("→")
        # Removed restriction on single alpha keys to allow recording them
        # if len(modifiers_list) == 0 and not is_f1_to_f12 and key_char.isalpha():
        #     return None

        app_logger.info(f"gen_key_str接收到: key_char='{key_char}', modifiers={modifiers_list}, repeat={repeat}")

        # 格式化按键组合
        key_mods = [x for x in modifiers_list]
        if key_char.isalpha():
            key_mods.append(key_char.upper())
        key_str = self.process_key_arr(key_mods)

        return key_str

    def gen_modifiers_list(self, key_char: str, modifiers, repeat: bool) -> list[str]:
        modifiers_list = []

        if self.check_is_command_pressed(key_char, modifiers, repeat):
            modifiers_list.append("COMMAND")
        if self.check_is_ctrl_pressed(key_char, modifiers, repeat):
            modifiers_list.append("CTRL")
        if self.check_is_shift_pressed(key_char, modifiers, repeat):
            modifiers_list.append("SHIFT")
        if self.check_is_alt_pressed(key_char, modifiers, repeat):
            modifiers_list.append("ALT")
        return modifiers_list

    def check_is_ignore(self, key_char: str, modifiers, repeat: bool) -> bool:
        is_f1_to_f12 = self.check_is_f1_to_f12(key_char)
        if is_f1_to_f12:
            return True
        modifiers_list = self.gen_modifiers_list(key_char, modifiers, repeat)
        if modifiers_list is None and len(modifiers_list) == 0 and len(key_char) == 1:
            app_logger.info("modifiers_list", modifiers_list, len(modifiers_list), len(key_char))
            return True

        if key_char == "\x10":
            return True
        if key_char == "\x11":
            return True
        if key_char == "\x12":
            return True

        return False

    def check_is_ctrl_pressed(self, key_char: str, modifiers, repeat: bool) -> bool:
        if hasattr(modifiers, "control") and modifiers.control:
            return True
        if hasattr(modifiers, "ctrl") and modifiers.ctrl:
            return True
        if hasattr(modifiers, "__getitem__"):
            if modifiers["ctrl"]:
                return True
        return False

    def check_is_command_pressed(self, key_char: str, modifiers, repeat: bool) -> bool:
        if hasattr(modifiers, "command") and modifiers.command:
            return True
        if hasattr(modifiers, "__getitem__"):
            if modifiers["command"]:
                return True
        return False

    def check_is_shift_pressed(self, key_char: str, modifiers, repeat: bool) -> bool:
        if hasattr(modifiers, "shift") and modifiers.shift:
            return True
        if hasattr(modifiers, "__getitem__"):
            if modifiers["shift"]:
                return True
        return False

    def check_is_alt_pressed(self, key_char: str, modifiers, repeat: bool) -> bool:
        if hasattr(modifiers, "alt") and modifiers.alt:
            return True
        if hasattr(modifiers, "__getitem__"):
            if modifiers["alt"]:
                return True
        return False

    def load_keybindings(self):
        """Load default and user keybindings"""
        # Load default keybindings
        default_path = Config.get_config_path("keybindings.json")
        try:
            self.default_keybindings = self._parse_keybindings(default_path)
            app_logger.info(f"加载默认快捷键配置: {len(self.default_keybindings)} 条")
        except Exception as e:
            app_logger.exception(f"加载默认快捷键配置失败: {e}")

        # Load user keybindings
        user_path = Config.get_config_path("keybindings-user.json")
        try:
            self.user_keybindings = self._parse_keybindings(user_path)
            app_logger.info(f"加载用户快捷键配置: {len(self.user_keybindings)} 条")
        except Exception as e:
            app_logger.exception(f"加载用户快捷键配置失败: {e}")

        # Build keybinding maps
        self._build_keybinding_maps()

    def _parse_keybindings(self, file):
        dst = []
        with open(file, "r", encoding="utf-8") as f:
            data = json.load(f)
            keybindings = data.get("keybindings", [])
            for item in keybindings:
                item["key"] = self.process_key_str(item["key"])
                dst.append(item)
        return dst

    def _build_keybinding_maps(self):
        """Build keybinding maps for quick lookup"""
        # Clear existing maps
        self.keybinding_map.clear()
        self.command_map.clear()

        # Process default keybindings first
        for binding in self.default_keybindings:
            self._add_binding_to_maps(binding)

        # Process user keybindings (will override defaults)
        for binding in self.user_keybindings:
            self._add_binding_to_maps(binding)

    def _add_binding_to_maps(self, binding: Dict[str, str]):
        """Add a single binding to the maps"""
        command = binding.get("command")
        key = binding.get("key")
        when = binding.get("when", "global")

        if not command or not key:
            return

        # Add to keybinding_map (key+when -> command)
        map_key = f"{key}@{when}"
        self.keybinding_map[map_key] = binding

        # Add to command_map (command -> [keys])
        if command not in self.command_map:
            self.command_map[command] = []
        self.command_map[command].append(key)

    def parse_key_sequence(self, key_str: str) -> List[Tuple[str, List[str]]]:
        """Parse a key sequence string into a list of key combinations

        Args:
            key_str: Key sequence string, e.g., "Ctrl+K Ctrl+T"

        Returns:
            List of tuples containing (key_char, modifiers)
        """
        sequences = []

        # Split by space to handle multi-key sequences
        key_combinations = key_str.split()

        for combo in key_combinations:
            # Split by '+' to get modifiers and key
            parts = combo.split("+")
            modifiers = [part.strip().lower() for part in parts[:-1]]
            key_char = parts[-1].strip().lower()

            sequences.append((key_char, modifiers))

        return sequences

    def format_key_sequence(self, key_char: str, modifiers: List[str]) -> str:
        """Format a key combination into a string

        Args:
            key_char: The main key character
            modifiers: List of modifier keys

        Returns:
            Formatted key string, e.g., "Ctrl+K"
        """
        # Sort modifiers for consistency
        modifier_order = {"ctrl": 0, "shift": 1, "alt": 2, "meta": 3}
        sorted_modifiers = sorted(modifiers, key=lambda m: modifier_order.get(m, 99))

        # Capitalize modifiers and key
        formatted_modifiers = [mod.capitalize() for mod in sorted_modifiers]
        formatted_key = key_char.capitalize() if len(key_char) == 1 else key_char.capitalize()

        # Combine into string
        return "+".join(formatted_modifiers + [formatted_key])


if __name__ == "__main__":
    print("Backspace")
