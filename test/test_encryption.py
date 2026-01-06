"""
测试密码加密解密功能
"""

import os

# 添加项目根目录到Python路径
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from common.auth import _decrypt_password, _encrypt_password, clear_credentials, load_credentials, save_credentials


class TestPasswordEncryption(unittest.TestCase):
    """测试密码加密解密功能"""

    def setUp(self):
        """测试前准备"""
        self.test_username = "test_user"
        self.test_password = "test_password_123"

    def test_encrypt_decrypt_password(self):
        """测试密码加密解密"""
        # 加密密码
        encrypted = _encrypt_password(self.test_password)
        self.assertNotEqual(encrypted, self.test_password)
        self.assertIsInstance(encrypted, str)

        # 解密密码
        decrypted = _decrypt_password(encrypted)
        self.assertEqual(decrypted, self.test_password)

    def test_save_and_load_credentials(self):
        """测试保存和加载凭据"""
        # 清除可能存在的凭据
        clear_credentials()

        # 保存凭据
        save_credentials(self.test_username, self.test_password, remember=True)

        # 加载凭据
        credentials = load_credentials()

        self.assertIsNotNone(credentials)
        assert credentials is not None
        self.assertEqual(credentials["username"], self.test_username)
        self.assertEqual(credentials["password"], self.test_password)
        self.assertTrue(credentials["remember"])

        # 清除凭据
        clear_credentials()

    def test_save_without_remember(self):
        """测试不记住登录时的情况"""
        # 清除可能存在的凭据
        clear_credentials()

        # 保存凭据但不记住
        save_credentials(self.test_username, self.test_password, remember=False)

        # 尝试加载凭据，应该返回None
        credentials = load_credentials()
        self.assertIsNone(credentials)

    def test_encrypted_storage_format(self):
        """测试加密存储格式"""
        # 清除可能存在的凭据
        clear_credentials()

        # 保存凭据
        save_credentials(self.test_username, self.test_password, remember=True)

        # 直接读取文件内容，检查密码是否已加密
        from common.auth import _CREDENTIALS_FILE

        if _CREDENTIALS_FILE.exists():
            import json

            with open(_CREDENTIALS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            # 密码应该不等于原始密码
            self.assertNotEqual(data["password"], self.test_password)
            # 验证是有效的base64编码
            import base64

            try:
                # 尝试URL安全的base64解码
                base64.urlsafe_b64decode(data["password"])
            except Exception:
                self.fail("密码不是有效的base64编码")
            # 密码长度应该明显大于原始密码（加密后）
            self.assertGreater(len(data["password"]), len(self.test_password))

        # 清除凭据
        clear_credentials()


if __name__ == "__main__":
    unittest.main()
