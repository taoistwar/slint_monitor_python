# 快捷键绑定 (Keybindings)

本文档详细说明了应用程序的快捷键系统，包括默认快捷键、如何自定义快捷键以及系统的架构设计。

## 默认快捷键 (Default Keybindings)

以下是系统默认配置的快捷键列表：

| 命令 ID (Command ID) | 默认快捷键 (Key) | 上下文 (When) | 描述 (Description) |
| :--- | :--- | :--- | :--- |
| `file.new` | `Ctrl+N` | global | 新建文件 |
| `file.open` | `Ctrl+O` | global | 打开文件 |
| `file.save` | `Ctrl+S` | editorFocus | 保存文件 |
| `file.saveAll` | `Ctrl+Shift+S` | global | 保存所有文件 |
| `file.close` | `Ctrl+W` | editorFocus | 关闭当前编辑器 |
| `file.closeAll` | `Ctrl+Shift+W` | global | 关闭所有编辑器 |
| `edit.undo` | `Ctrl+Z` | editorFocus | 撤销 |
| `edit.redo` | `Ctrl+Y` | editorFocus | 重做 |
| `edit.cut` | `Ctrl+X` | editorFocus | 剪切 |
| `edit.copy` | `Ctrl+C` | editorFocus | 复制 |
| `edit.paste` | `Ctrl+V` | editorFocus | 粘贴 |
| `edit.selectAll` | `Ctrl+A` | editorFocus | 全选 |
| `view.commandPalette` | `Ctrl+Shift+P` | global | 打开命令面板 |
| `view.explorer` | `Ctrl+Shift+E` | global | 切换到资源管理器 |
| `view.search` | `Ctrl+Shift+F` | global | 切换到搜索视图 |
| `editor.toggleTheme` | `Ctrl+K Ctrl+T` | global | 切换主题 |
| `editor.toggleLanguage` | `Ctrl+K Ctrl+L` | global | 切换语言 |

## 自定义快捷键 (Customization)

用户可以通过修改配置文件来自定义快捷键。

### 配置文件位置

- **默认配置**: `conf/keybindings.json` (不建议直接修改)
- **用户配置**: `conf/keybindings-user.json` (推荐)

### 配置格式

配置文件使用 JSON 格式，结构如下：

```json
{
  "keybindings": [
    {
      "command": "file.save",
      "key": "Ctrl+S",
      "when": "editorFocus",
      "description": "保存文件"
    }
  ]
}
```

### 覆盖规则

系统启动时会首先加载默认配置，然后加载用户配置。如果用户配置中存在相同的 `command` 和 `when` 组合，将覆盖默认配置。

## 架构设计 (Architecture)

快捷键系统主要由以下几个部分组成：

1.  **后端配置 (`monitor/keyboard_config.py`)**:
    - 负责加载 `json` 配置文件。
    - 提供 `KeyboardConfig` 类来管理和查询快捷键。
    - 解析按键序列（如 `Ctrl+K Ctrl+T`）。

2.  **UI 显示 (`ui/misc/global_keybindings.slint`)**:
    - 定义了 `KeybindingsConfig` 结构体，用于存储需要在 UI 中显示的快捷键字符串。
    - `GlobalKeybindings` 全局单例通过 `config` 属性暴露这些配置。
    - 菜单项通过绑定 `GlobalKeybindings.config.xxx` 来动态显示当前生效的快捷键。

3.  **事件处理 (`main.py`)**:
    - `MainWindow` 类在初始化时会读取配置，并更新 UI 显示。
    - `handle_key_event` 方法负责接收 Slint UI 传递的键盘事件，并根据配置查找对应的命令。
    - 支持单键（如 `Ctrl+S`）和组合键序列（如 `Ctrl+K Ctrl+T`）。

## 添加新快捷键 (For Developers)

若要添加新的快捷键支持：

1.  在 `conf/keybindings.json` 中添加新的默认配置。
2.  在 `main.py` 的 `_init_command_handlers` 中注册命令处理函数。
3.  如果需要在 UI 中显示（如菜单项），请更新：
    - `ui/misc/global_keybindings.slint`: 在 `KeybindingsConfig` 中添加字段。
    - `main.py`: 在 `update_keybinding_displays` 中添加映射。
    - 对应的 `.slint` UI 文件: 绑定新的配置字段。
