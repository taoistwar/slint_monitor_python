from monitor.sdk import commands, window


def activate(context):
    print("Hello World plugin activated!")

    def say_hello():
        window.show_information_message("Hello from Plugin!")

    def show_test_notifications():
        """测试所有类型的通知消息"""
        # 信息通知
        window.show_information_message("这是一条信息通知 - Info Notification", duration=5000)

        # 警告通知
        window.show_warning_message("这是一条警告通知 - Warning Notification", duration=5000)

        # 错误通知
        window.show_error_message("这是一条错误通知 - Error Notification", duration=5000)

        # 成功通知
        window.show_success_message("这是一条成功通知 - Success Notification", duration=3000)

    def show_test_status_message():
        """显示状态栏消息提示"""
        window.show_message("这是一条状态栏消息提示，10秒后自动消失。")

    commands.register_command("hello.world", say_hello, "Hello World Plugin Command")
    commands.register_command("hello.showNotifications", show_test_notifications, "Hello Test All Notification Types")
    commands.register_command("hello.showStatusMessage", show_test_status_message, "Hello Show Status Bar Message")
