#!/usr/bin/env python3
"""
Test script for gettext implementation
"""

import sys
from pathlib import Path

# Add the project root to the path
sys.path.insert(0, str(Path(__file__).parent))

from monitor.lang_config_gettext import get_supported_languages, load_lang_config


def test_gettext_implementation():
    """
    Test gettext implementation
    """
    print("Testing gettext implementation...")

    # Test 1: Get supported languages
    print("\n1. Testing get_supported_languages():")
    languages = get_supported_languages()
    print(f"Supported languages: {languages}")

    # Test 2: Load Chinese configuration
    print("\n2. Testing load_lang_config('zh_CN'):")
    (zh_config, zh_translation) = load_lang_config("zh_CN")
    if zh_config:
        print("✓ Chinese configuration loaded successfully")
        print(f"   - Language name: {zh_config.get('language_name')}")
        print(f"   - Login title: {zh_config.get('login', {}).get('title')}")
        print(f"   - Menu file: {zh_config.get('menu', {}).get('file')}")
    else:
        print("✗ Failed to load Chinese configuration")

    # Test 3: Load English configuration
    print("\n3. Testing load_lang_config('en_US'):")
    (en_config, en_translation) = load_lang_config("en_US")
    if en_config:
        print("✓ English configuration loaded successfully")
        print(f"   - Language name: {en_config.get('language_name')}")
        print(f"   - Login title: {en_config.get('login', {}).get('title')}")
        print(f"   - Menu file: {en_config.get('menu', {}).get('file')}")
    else:
        print("✗ Failed to load English configuration")

    # Test 4: Load Japanese configuration
    print("\n4. Testing load_lang_config('ja_JP'):")
    (ja_config, ja_translation) = load_lang_config("ja_JP")
    if ja_config:
        print("✓ Japanese configuration loaded successfully")
        print(f"   - Language name: {ja_config.get('language_name')}")
        print(f"   - Login title: {ja_config.get('login', {}).get('title')}")
        print(f"   - Menu file: {ja_config.get('menu', {}).get('file')}")
    else:
        print("✗ Failed to load Japanese configuration")

    print("\nTest completed!")


if __name__ == "__main__":
    test_gettext_implementation()
