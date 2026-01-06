#!/usr/bin/env python3
"""
测试键盘快捷键配置对话框功能
"""

import slint
import time

# 加载主UI
from pathlib import Path
try:
    script_dir = Path(__file__).parent
    ui_path = script_dir / "ui" / "main.slint"
    main_ui = slint.load_file(
        ui_path,
        library_paths={"material": script_dir / "material-1.0" / "material.slint"},
        translation_domain="monitor",
    )
    print(f"✅ 成功加载main.slint文件: {ui_path}")
except Exception as e:
    print(f"❌ 加载main.slint文件失败: {e}")
    import traceback
    traceback.print_exc()
    exit(1)

# 创建主UI实例
try:
    ui = main_ui.MainWindow()
    print("✅ 成功创建MainWindow实例")
except Exception as e:
    print(f"❌ 创建MainWindow实例失败: {e}")
    exit(1)

# 测试显示键盘配置对话框
try:
    print("\n🔧 测试显示键盘配置对话框...")
    ui.show_keyboard_config()
    print("✅ 调用show_keyboard_config()成功")
    
    # 等待对话框显示
    time.sleep(1)
    
    # 测试重置为默认值功能
    print("\n🔧 测试重置为默认值功能...")
    keyboard_config_dialog = ui.get_property("keyboard_config_dialog")
    if keyboard_config_dialog:
        print("✅ 成功获取keyboard_config_dialog对象")
        
        # 测试保存快捷键功能
        print("\n🔧 测试保存快捷键功能...")
        # 这里我们创建一个空的快捷键列表来测试保存功能
        empty_keybindings = []
        keyboard_config_dialog.save_keybindings(empty_keybindings)
        print("✅ 调用save_keybindings()成功")
        
        # 测试取消功能
        print("\n🔧 测试取消功能...")
        keyboard_config_dialog.cancel()
        print("✅ 调用cancel()成功")
        
        # 测试重置为默认值功能
        print("\n🔧 再次测试重置为默认值功能...")
        ui.show_keyboard_config()
        time.sleep(1)
        keyboard_config_dialog.reset_to_defaults()
        print("✅ 调用reset_to_defaults()成功")
        
        # 关闭对话框
        keyboard_config_dialog.cancel()
    else:
        print("❌ 无法获取keyboard_config_dialog对象")
        
except Exception as e:
    print(f"❌ 测试键盘配置对话框功能失败: {e}")
    import traceback
    traceback.print_exc()

print("\n🎉 所有测试完成！")
