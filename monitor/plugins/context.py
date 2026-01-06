from typing import Callable, List


class ExtensionContext:
    """
    Context passed to the plugin's activate function.
    Allows the plugin to register disposables (cleanup functions).
    """

    def __init__(self, plugin_id: str):
        self.plugin_id = plugin_id
        self.subscriptions: List[Callable] = []

    def subscribe(self, disposable: Callable):
        """Add a disposable to be called when the plugin is deactivated."""
        self.subscriptions.append(disposable)

    def dispose(self):
        """Call all registered disposables."""
        for disposable in self.subscriptions:
            try:
                disposable()
            except Exception as e:
                print(f"Error disposing plugin {self.plugin_id}: {e}")
        self.subscriptions.clear()
