from typing import Callable

from monitor.plugins.manager import get_plugin_manager


class Commands:
    @staticmethod
    def register_command(command_id: str, callback: Callable, title: str = ""):
        """Register a command."""
        manager = get_plugin_manager()
        if manager:
            manager.register_command(command_id, callback, title)


class Window:
    @staticmethod
    def show_information_message(message: str, duration: int = 5000):
        """Show an information message."""
        print(f"[Info] {message}")
        manager = get_plugin_manager()
        if manager and manager.ui_delegate:
            # 0 = info
            manager.ui_delegate.show_notification(message, notification_type=0, duration=duration)

    @staticmethod
    def show_warning_message(message: str, duration: int = 5000):
        """Show a warning message."""
        print(f"[Warning] {message}")
        manager = get_plugin_manager()
        if manager and manager.ui_delegate:
            # 1 = warning
            manager.ui_delegate.show_notification(message, notification_type=1, duration=duration)

    @staticmethod
    def show_error_message(message: str, duration: int = 5000):
        """Show an error message."""
        print(f"[Error] {message}")
        manager = get_plugin_manager()
        if manager and manager.ui_delegate:
            # 2 = error
            manager.ui_delegate.show_notification(message, notification_type=2, duration=duration)

    @staticmethod
    def show_success_message(message: str, duration: int = 3000):
        """Show a success message."""
        print(f"[Success] {message}")
        manager = get_plugin_manager()
        if manager and manager.ui_delegate:
            # 3 = success
            manager.ui_delegate.show_notification(message, notification_type=3, duration=duration)

    @staticmethod
    def show_message(message: str, duration: int = 10000):
        """Set a status bar message.

        Args:
            message: The message to display in the status bar
            duration: Duration in milliseconds after which the message will clear (default: 10000ms)
        """
        print(f"[Status Bar] {message}")
        manager = get_plugin_manager()
        if manager and manager.ui_delegate:
            # Call the UI delegate's show_message method
            manager.ui_delegate.show_message(message, duration)


class Workspace:
    @staticmethod
    def open_text_document(path: str):
        """Open a text document."""
        print(f"[Workspace] Opening {path}")
        manager = get_plugin_manager()
        if manager and manager.ui_delegate:
            manager.ui_delegate.open_file(path)


# Singleton instances for easy access
commands = Commands()
window = Window()
workspace = Workspace()
