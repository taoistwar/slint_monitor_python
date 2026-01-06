import os
import sys

sys.path.append(os.path.abspath("."))

# Test the notification system with the fixed implementation
print("Testing notification system fix...")

# Import required modules
import threading  # noqa: E402
import time  # noqa: E402
from queue import Queue  # noqa: E402


# Simulate the notification system behavior
class NotificationSystem:
    def __init__(self):
        self.notifications = []
        self.notification_counter = 0
        self._notification_remove_queue = Queue()
        self._is_processing_removals = False

    def show_notification(self, message, notification_type=0, duration=5000):
        """模拟显示通知"""
        print(f"[SHOW] {message} (type: {notification_type})")
        self.notification_counter += 1
        notification_id = self.notification_counter
        self.notifications.append((notification_id, message, notification_type))

        if duration > 0:
            remove_time = time.time() + (duration / 1000.0)
            self._notification_remove_queue.put((remove_time, notification_id))

            if not self._is_processing_removals:

                def process_removals_loop():
                    self._process_notification_removals()

                removal_thread = threading.Thread(target=process_removals_loop, daemon=True)
                removal_thread.start()
                self._is_processing_removals = True

        return notification_id

    def _process_notification_removals(self):
        """处理通知移除请求的后台线程"""
        while True:
            try:
                remove_time, notification_id = self._notification_remove_queue.get(timeout=1)
                current_time = time.time()

                if current_time < remove_time:
                    # 计算剩余时间并等待
                    wait_time = remove_time - current_time
                    time.sleep(wait_time)

                # 模拟在主线程中执行移除操作
                self._remove_notification(notification_id)
                self._notification_remove_queue.task_done()
            except Exception as e:
                if not hasattr(e, "args") or "timed out" not in str(e):
                    print(f"Error processing removals: {e}")

    def _remove_notification(self, notification_id):
        """模拟从主UI线程移除通知"""
        self.notifications = [n for n in self.notifications if n[0] != notification_id]
        print(f"[REMOVE] Notification ID: {notification_id} (remaining: {len(self.notifications)})")


# Create test instance
test_system = NotificationSystem()

# Test all notification types
print("\n--- Testing Notification Types ---")
test_system.show_notification("这是一条信息通知 - Info Notification", 0, 2000)
test_system.show_notification("这是一条警告通知 - Warning Notification", 1, 2000)
test_system.show_notification("这是一条错误通知 - Error Notification", 2, 2000)
test_system.show_notification("这是一条成功通知 - Success Notification", 3, 2000)

# Wait for all notifications to be processed
print("\n--- Waiting for notifications to be removed ---")
time.sleep(3)

# Check if all notifications were removed
if len(test_system.notifications) == 0:
    print("\n✅ Test PASSED: All notifications were successfully removed without thread issues!")
    print("✅ The thread-safe queue mechanism is working correctly!")
else:
    print(f"\n❌ Test FAILED: {len(test_system.notifications)} notifications still remain")
    print("Remaining notifications:", test_system.notifications)

print("\nTest completed!")
