#!/usr/bin/env python3
"""
测试记住登录功能的脚本
"""

import json
from pathlib import Path
from datetime import datetime, timedelta

# 导入我们的凭据管理函数
from main import save_credentials, load_credentials, clear_credentials, CREDENTIALS_FILE

def test_save_and_load_credentials():
    """测试保存和加载凭据"""
    print("=== 测试保存和加载凭据 ===")
    
    # 清除之前的凭据
    clear_credentials()
    
    # 保存测试凭据
    username = "testuser"
    password = "testpass"
    remember = True
    
    print(f"保存凭据: {username}, 记住登录: {remember}")
    save_credentials(username, password, remember)
    
    # 检查文件是否存在
    if CREDENTIALS_FILE.exists():
        print("✓ 凭据文件已创建")
        
        # 读取并显示文件内容
        with open(CREDENTIALS_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
        print(f"文件内容: {data}")
        
        # 测试加载
        loaded = load_credentials()
        if loaded:
            print(f"✓ 成功加载凭据: {loaded['username']}")
            print(f"记住登录: {loaded['remember']}")
            print(f"保存时间: {loaded['saved_time']}")
            print(f"过期时间: {loaded['expires_time']}")
        else:
            print("✗ 加载凭据失败")
    else:
        print("✗ 凭据文件未创建")

def test_expired_credentials():
    """测试过期凭据"""
    print("\n=== 测试过期凭据 ===")
    
    # 创建一个过期的凭据文件
    expired_credentials = {
        "username": "expireduser",
        "password": "expiredpass",
        "remember": True,
        "saved_time": (datetime.now() - timedelta(days=35)).isoformat(),
        "expires_time": (datetime.now() - timedelta(days=5)).isoformat()
    }
    
    with open(CREDENTIALS_FILE, 'w', encoding='utf-8') as f:
        json.dump(expired_credentials, f)
    
    print("创建了过期的凭据文件")
    
    # 尝试加载
    loaded = load_credentials()
    if loaded is None:
        print("✓ 过期凭据被正确拒绝并删除")
    else:
        print("✗ 过期凭据未被正确处理")

def test_no_remember():
    """测试不记住登录的情况"""
    print("\n=== 测试不记住登录 ===")
    
    # 保存但不记住登录
    username = "tempuser"
    password = "temppass"
    remember = False
    
    print(f"保存凭据但不记住: {username}, 记住登录: {remember}")
    save_credentials(username, password, remember)
    
    # 检查文件是否被删除
    if not CREDENTIALS_FILE.exists():
        print("✓ 不记住登录时，凭据文件被正确删除")
    else:
        print("✗ 不记住登录时，凭据文件未被删除")

if __name__ == "__main__":
    print("开始测试记住登录功能...")
    
    test_save_and_load_credentials()
    test_expired_credentials()
    test_no_remember()
    
    # 清理测试文件
    clear_credentials()
    
    print("\n测试完成！")
