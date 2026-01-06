import os
import sys
from unittest.mock import MagicMock

# Mock common.logger
mock_logger = MagicMock()
sys.modules["common.logger"] = mock_logger
sys.modules["common.logger"].app_logger = MagicMock()

# Add the project root to sys.path
sys.path.append(os.getcwd())

from monitor.help.keyboard_help import gen_key_str


class MockModifiers:
    def __init__(self, control=False, shift=False, alt=False, command=False):
        self.control = control
        self.shift = shift
        self.alt = alt
        self.command = command
        self.ctrl = control  # Alias


def test_key(char, modifiers, repeat=False):
    res = gen_key_str(char, modifiers, repeat)
    print(f"Key: '{char}', Mods: {modifiers.__dict__} -> Result: {res}")


print("--- Testing gen_key_str ---")
test_key("a", MockModifiers())  # Should be "A" now
test_key("a", MockModifiers(control=True))  # CTRL+A
test_key("c", MockModifiers(control=True, shift=True))  # CTRL+SHIFT+C
test_key("\uf704", MockModifiers())  # F1
test_key("Escape", MockModifiers())  # ESCAPE
test_key(" ", MockModifiers(control=True))  # CTRL+SPACE
