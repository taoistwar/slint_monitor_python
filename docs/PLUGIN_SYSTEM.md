# 插件系统文档

本文档描述了应用程序中插件系统的架构和使用方法。该系统设计类似于 VS Code 的扩展架构，允许开发者通过定义的 API 扩展应用程序的功能。

## 架构

插件系统由以下核心组件组成：

1.  **插件管理器 (Plugin Manager)**：负责发现、加载和管理插件的生命周期。
2.  **扩展上下文 (Extension Context)**：在插件激活时传递给插件的上下文对象，允许插件注册资源和订阅。
3.  **SDK (`monitor.sdk`)**：暴露给插件用于与应用程序交互的一组 API（例如：命令、窗口、工作区）。

## 插件结构

一个插件是一个包含 `plugin.json` 清单文件和插件源代码的目录。

### 目录结构

```
my-plugin/
├── plugin.json       # 插件清单
├── main.py           # 入口点（可配置）
└── resources/        # 图标、图片等资源
```

### 清单格式 (`plugin.json`)

`plugin.json` 文件描述了插件的元数据和贡献点。

```json
{
  "id": "publisher.plugin-name",
  "version": "0.0.1",
  "name": "我的插件",
  "description": "插件的简要描述",
  "main": "main.py",
  "contributes": {
    "commands": [
      {
        "command": "myPlugin.hello",
        "title": "你好世界"
      }
    ]
  }
}
```

-   **id**: 插件的唯一标识符。
-   **version**: 语义化版本字符串。
-   **name**: 人类可读的名称。
-   **main**: 入口点脚本的相对路径。
-   **contributes**: 贡献点声明（命令、菜单等）。

## 开发插件

### 入口点

入口点脚本（例如 `main.py`）必须定义一个 `activate` 函数。

```python
from monitor.sdk import commands, window

def activate(context):
    """
    当插件被激活时调用。
    :param context: ExtensionContext 对象
    """
    print("我的插件已激活！")

    def say_hello():
        window.show_information_message("来自我的插件的问候！")

    # 注册命令
    commands.register_command("myPlugin.hello", say_hello)
```

### API 参考

`monitor.sdk` 包提供以下模块：

#### `commands`

-   `register_command(command_id: str, callback: Callable)`: 注册命令处理程序。

#### `window`

-   `show_information_message(message: str)`: 显示信息消息。
-   `show_error_message(message: str)`: 显示错误消息。

#### `workspace`

-   `open_text_document(path: str)`: 在编辑器中打开文本文档。

## 生命周期

1.  **发现**：应用程序在启动时扫描 `plugins` 目录。
2.  **激活**：插件会自动激活（当前）或在访问其贡献点时懒加载激活。
3.  **停用**：应用程序关闭时插件会被停用。

## 示例

请参阅 `plugins/hello-world` 以获取工作示例。
