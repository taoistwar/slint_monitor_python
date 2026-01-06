import importlib.util
import json
import sys
from pathlib import Path
from typing import Any, Callable, Dict

from common.config import Config
from common.logger import app_logger
from monitor.plugins.context import ExtensionContext

# Global instance
_plugin_manager = None


def get_plugin_manager():
    return _plugin_manager


class PluginManager:
    def __init__(self, ui_delegate=None):
        global _plugin_manager
        _plugin_manager = self

        self.plugins: Dict[str, Any] = {}
        self.commands: Dict[str, Callable] = {}
        self.ui_delegate = ui_delegate
        self.contexts: Dict[str, ExtensionContext] = {}

    def load_plugins(self):
        """Load plugins from the specified directory."""
        plugin_dir = Config.get_plugin_path()
        plugin_path = Path(plugin_dir)
        if not plugin_path.exists():
            app_logger.warning(f"Plugin directory does not exist: {plugin_dir}")
            return

        app_logger.info(f"Loading plugins from: {plugin_dir}")
        for item in plugin_path.iterdir():
            if item.is_dir():
                self._load_plugin(item)

    def _load_plugin(self, plugin_dir: Path):
        """Load a single plugin."""
        manifest_file = plugin_dir / "plugin.json"
        if not manifest_file.exists():
            return

        try:
            with open(manifest_file, "r", encoding="utf-8") as f:
                manifest = json.load(f)

            plugin_id = manifest.get("id")
            if not plugin_id:
                app_logger.exception(f"Plugin manifest missing 'id' in {plugin_dir}")
                return

            app_logger.info(f"Found plugin: {manifest.get('name')} ({plugin_id})")

            # Store manifest
            self.plugins[plugin_id] = {"manifest": manifest, "dir": plugin_dir, "active": False}

            # Activate if needed (for now, auto-activate all)
            self.activate_plugin(plugin_id)

        except Exception as e:
            app_logger.exception(f"Failed to load plugin from {plugin_dir}: {e}")

    def activate_plugin(self, plugin_id: str):
        """Activate a plugin."""
        plugin_info = self.plugins.get(plugin_id)
        if not plugin_info or plugin_info["active"]:
            return

        manifest = plugin_info["manifest"]
        main_file = manifest.get("main")
        if not main_file:
            return

        plugin_dir = plugin_info["dir"]
        main_path = plugin_dir / main_file

        if not main_path.exists():
            app_logger.exception(f"Plugin entry point not found: {main_path}")
            return

        try:
            # Import the module dynamically
            spec = importlib.util.spec_from_file_location(f"plugin.{plugin_id}", main_path)
            if spec and spec.loader:
                module = importlib.util.module_from_spec(spec)
                sys.modules[f"plugin.{plugin_id}"] = module
                spec.loader.exec_module(module)

                if hasattr(module, "activate"):
                    context = ExtensionContext(plugin_id)
                    self.contexts[plugin_id] = context
                    module.activate(context)
                    plugin_info["active"] = True
                    app_logger.info(f"Activated plugin: {plugin_id}")
                else:
                    app_logger.warning(f"Plugin {plugin_id} has no activate function")

        except Exception as e:
            app_logger.exception(f"Failed to activate plugin {plugin_id}: {e}")

    def register_command(self, command_id: str, callback: Callable, title: str = ""):
        """Register a command handler."""
        app_logger.info(f"Registering command: {command_id}")
        self.commands[command_id] = {"callback": callback, "title": title}

    def has_command(self, command_code: str) -> bool:
        """Check if a command_code is registered."""
        return command_code in self.commands

    def execute_command(self, command_code: str, *args, **kwargs) -> bool:
        """Execute a registered command_code."""
        if command_code in self.commands:
            try:
                self.commands[command_code]["callback"](*args, **kwargs)
            except Exception as e:
                app_logger.exception(f"Error executing command {command_code}: {e}")
            return False
        else:
            app_logger.warning(f"Command not found: {command_code}")
            return False

    def get_all_commands(self):
        """Get all registered command IDs."""
        return list(self.commands.keys())

    def get_all_commands_metadata(self):
        """Get all commands with metadata."""
        return [{"id": cmd_id, "title": info["title"]} for cmd_id, info in self.commands.items()]
