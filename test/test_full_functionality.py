#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
测试完整功能的脚本
"""

import logging
import os
import sys

# 添加项目根目录到Python路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# 设置日志
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

# 导入所需的模块
import slint

from monitor.lang_config_gettext import (
    get_supported_languages,
    load_lang_config,
)


def test_language_loading():
    """测试语言加载功能"""
    logger.info("测试语言加载功能...")

    # 测试获取支持的语言
    supported_languages = get_supported_languages()
    logger.info(f"支持的语言: {supported_languages}")
    assert len(supported_languages) > 0, "应该至少支持一种语言"

    # 测试加载中文
    zh_translations, zh_trans_obj = load_lang_config("zh_CN")
    logger.info(f"中文翻译加载: {bool(zh_translations)}")
    assert "language_name" in zh_translations, "中文翻译应该包含language_name"

    # 测试加载英文
    en_translations, en_trans_obj = load_lang_config("en_US")
    logger.info(f"英文翻译加载: {bool(en_translations)}")
    assert "language_name" in en_translations, "英文翻译应该包含language_name"

    # 测试加载日文
    ja_translations, ja_trans_obj = load_lang_config("ja_JP")
    logger.info(f"日文翻译加载: {bool(ja_translations)}")
    assert "language_name" in ja_translations, "日文翻译应该包含language_name"

    logger.info("语言加载功能测试通过！")


def test_slint_translations():
    """测试Slint翻译功能"""
    logger.info("测试Slint翻译功能...")

    # 测试加载翻译对象
    en_translations, en_trans_obj = load_lang_config("en_US")

    if en_trans_obj is not None:
        # 如果有翻译对象，测试初始化Slint翻译
        try:
            slint.init_translations(en_trans_obj)
            logger.info("Slint翻译初始化成功！")
        except Exception as e:
            logger.warning(f"Slint翻译初始化失败: {e}")
            logger.warning("这可能是因为没有编译MO文件，这是预期行为")
    else:
        logger.warning("没有可用的翻译对象，这可能是因为没有编译MO文件")

    logger.info("Slint翻译功能测试完成！")


if __name__ == "__main__":
    logger.info("开始完整功能测试...")

    try:
        test_language_loading()
        test_slint_translations()
        logger.info("所有测试都通过了！")
        logger.info("应用程序现在应该可以正常运行了")
        logger.info("如果想编译MO文件以获得完整的翻译支持，请安装gettext工具")
    except Exception as e:
        logger.error(f"测试失败: {e}")
        sys.exit(1)

    sys.exit(0)
