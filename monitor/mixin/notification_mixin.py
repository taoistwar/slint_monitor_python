from globals import main_ui


class NotificationMixin:
    def get_notification_type(self, notification_type: int | str = "info") -> main_ui.NotificationType:
        if isinstance(notification_type, int):
            return self.get_notification_type_int(notification_type)
        elif isinstance(notification_type, str):
            return self.get_notification_type_str(notification_type)
        else:
            return main_ui.NotificationType.info

    def get_notification_type_int(self, notification_type: int = 0) -> main_ui.NotificationType:
        notification_type_map = {
            0: main_ui.NotificationType.info,
            1: main_ui.NotificationType.warning,
            2: main_ui.NotificationType.error,
            3: main_ui.NotificationType.success,
        }
        notification_type_enum = notification_type_map.get(notification_type, main_ui.NotificationType.info)
        return notification_type_enum

    def get_notification_type_str(self, notification_type: str = "info") -> main_ui.NotificationType:
        if notification_type == "info":
            return main_ui.NotificationType.info
        elif notification_type == "warning":
            return main_ui.NotificationType.warning
        elif notification_type == "error":
            return main_ui.NotificationType.error
        elif notification_type == "success":
            return main_ui.NotificationType.success
        else:
            return main_ui.NotificationType.info
