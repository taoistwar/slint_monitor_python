BUILTIN_COMMANDS = [
    {"id": "file.new", "title": "File: New File"},
    {"id": "file.open", "title": "File: Open File"},
    {"id": "file.save", "title": "File: Save"},
    {"id": "file.saveAll", "title": "File: Save All"},
    {"id": "file.close", "title": "File: Close Editor"},
    {"id": "file.closeAll", "title": "File: Close All Editors"},
    {"id": "view.commandPalette", "title": "View: Command Palette"},
    {"id": "view.explorer", "title": "View: Show Explorer"},
    {"id": "view.search", "title": "View: Show Search"},
    {"id": "editor.toggleTheme", "title": "Editor: Toggle Theme"},
    {"id": "editor.toggleTheme", "title": "Editor: Toggle Theme"},
    {"id": "editor.toggleLanguage", "title": "Editor: Toggle Language"},
    {"id": "tools.open", "title": "Tools: Open Tools"},
]


class CommandMixin:
    def get_all_commands(self, plugin_commands):
        """Get all available commands (built-in + plugins)"""
        commands = []

        # Add built-in commands
        commands.extend(BUILTIN_COMMANDS)

        # Add plugin commands

        commands.extend(plugin_commands)

        return commands
