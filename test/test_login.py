#!/usr/bin/env python3
"""
登录功能测试脚本 - LDAP认证测试（使用ldap3）
"""

from common.auth import authenticate_user


def test_ldap_login():
    username = "ningguanyi"
    password = "Ningguanyi@2025"
    success = authenticate_user(username, password)
    status = "✓" if success else "✗"
    print(f"{status} 验证LDAP登录 {'成功' if success else '失败'}")


if __name__ == "__main__":
    test_ldap_login()
