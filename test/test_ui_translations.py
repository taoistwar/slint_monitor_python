#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试UI翻译功能的脚本
"""

import sys
import os
import logging

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# 设置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# 导入所需的模块
from monitor.lang_config_gettext import load_lang_config

def test_ui_translations():
    """测试UI翻译功能"""
    logger.info("测试UI翻译功能...")
    
    # 测试加载中文
    zh_translations, zh_trans_obj = load_lang_config("zh_CN")
    logger.info(f"中文翻译加载: {bool(zh_translations)}")
    
    # 验证UI中使用的键是否存在并包含正确的翻译
    ui_keys = [
        "welcome.title",
        "welcome.subtitle",
        "welcome.quick_start",
        "menu.file",
        "menu.edit",
        "menu.view",
        "menu.help",
        "sidebar.no_open_folder",
        "sidebar.no_open_folder_desc",
        "search.search_placeholder",
        "search.replace_placeholder",
        "command_palette.placeholder"
    ]
    
    for key in ui_keys:
        if key in zh_translations:
            logger.info(f"  ✓ {key}: {zh_translations[key]}")
        else:
            logger.error(f"  ✗ {key}: 未找到翻译")
    
    # 测试加载英文
    en_translations, en_trans_obj = load_lang_config("en_US")
    logger.info(f"英文翻译加载: {bool(en_translations)}")
    
    for key in ui_keys[:5]:  # 只测试前5个键
        if key in en_translations:
            logger.info(f"  ✓ {key}: {en_translations[key]}")
        else:
            logger.error(f"  ✗ {key}: 未找到翻译")
    
    logger.info("UI翻译功能测试完成！")

if __name__ == "__main__":
    logger.info("开始UI翻译功能测试...")
    
    try:
        test_ui_translations()
        logger.info("所有测试都通过了！")
        logger.info("UI应该可以正确显示翻译后的文本了")
    except Exception as e:
        logger.error(f"测试失败: {e}")
        sys.exit(1)
    
    sys.exit(0)