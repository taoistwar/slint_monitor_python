#!/usr/bin/env python3
"""
测试handle_key_event回调函数是否能够正常触发
"""

import time
from pathlib import Path

import slint
from common.logger import app_logger

# 注册语言文件路径
lang_dir = Path(__file__).parent / "conf" / "lang"

# 加载主界面
try:
    main_ui = slint.load_file(
        Path(__file__).parent / "ui" / "main.slint",
        library_paths={"material": Path(__file__).parent / "material-1.0" / "material.slint"},
        translation_domain="monitor",
    )
    print(f"✅ 成功加载main.slint文件")
except Exception as e:
    print(f"❌ 加载main.slint文件失败: {e}")
    exit(1)

# 自定义MainWindow类，用于测试handle_key_event回调
class TestMainWindow(main_ui.MainWindow):
    def __init__(self):
        super().__init__()
        self.key_event_triggered = False
        self.last_key_char = None
        self.last_modifiers = None
    
    @slint.callback  # type: ignore
    def handle_key_event(self, key_char: str, modifiers):
        """处理键盘事件 (从Slint UI调用)"""
        print(f"✅ handle_key_event被触发!")
        print(f"   按键: {key_char}")
        print(f"   修饰键: {modifiers}")
        
        self.key_event_triggered = True
        self.last_key_char = key_char
        
        # 将KeyboardModifiers对象转换为modifiers列表
        modifiers_list = []
        if hasattr(modifiers, 'ctrl') and modifiers.ctrl:
            modifiers_list.append('ctrl')
        if hasattr(modifiers, 'shift') and modifiers.shift:
            modifiers_list.append('shift')
        if hasattr(modifiers, 'alt') and modifiers.alt:
            modifiers_list.append('alt')
        if hasattr(modifiers, 'meta') and modifiers.meta:
            modifiers_list.append('meta')
            
        self.last_modifiers = modifiers_list
        
        print(f"   转换后的修饰键列表: {modifiers_list}")
        return True

try:
    # 创建TestMainWindow实例
    ui = TestMainWindow()
    print("✅ 成功创建TestMainWindow实例")
    
    # 显示应用程序
    print("\n🔧 显示应用程序窗口...")
    ui.show()
    
    # 等待应用程序窗口显示
    time.sleep(1)
    
    # 提示用户按下键盘按键来测试
    print("\n💡 请按下任意键盘按键来测试handle_key_event回调是否被触发...")
    print("   例如: Ctrl+S, Shift+A, Alt+Tab等")
    print("   按下Ctrl+C退出测试")
    
    # 运行应用程序事件循环
    try:
        slint.run_event_loop()
    except KeyboardInterrupt:
        print("\n\n🔚 测试结束")
        
        # 检查是否有键盘事件被触发
        if ui.key_event_triggered:
            print("\n🎉 测试结果: handle_key_event回调函数能够正常触发！")
            print(f"   最后一个触发的按键: {ui.last_key_char}")
            print(f"   最后一组修饰键: {ui.last_modifiers}")
        else:
            print("\n❌ 测试结果: handle_key_event回调函数没有被触发")
            
        # 关闭应用程序
        ui.hide()
        slint.quit_event_loop()
    
except Exception as e:
    print(f"❌ 测试过程中发生错误: {e}")
    import traceback
    traceback.print_exc()
