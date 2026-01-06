# Slint Monitor Python

## About

### Prerequisites

In order to use this template and build a Python application, you need to install a few tools:

- [Python 3](https://python.org/)
- [uv](https://docs.astral.sh/uv/)

### Usage

1. git clone this repository:
   ```
   git clone https://github.com/taoistwar/slint_monitor_python.git
   ```
2. change into the project directory:
   ```
   cd slint_monitor_python
   ```
3. Run the application binary
   ```
   uv run main.py
   ```



## Roadmap

### TODO

- 快捷键
  - [ ] 支持按键序列状态，例如 `Ctrl+K Ctrl+S` 触发键盘快捷盘配置

- 编辑器
  - 代码编辑器相关功能
    - [ ] 支持代码格式化
    - [ ] 支持代码高亮
    - [ ] 支持代码自动补全
  - 图片编辑器
    - [ ] 支持图片裁切
    - [x] 支持图片缩放
    - [x] 支持图片旋转
    - [ ] 支持图片滤镜
- notification
  - [ ] 多条通知时，定时关闭重置

### Pending

- 编辑器
  - 代码编辑器相关功能
    - [ ] 支持代码高亮，Slint 暂时没有 rich text ……

### 已完成

- 通知系统
  - [x] 状态栏最右边显示通知图标，点击可打开通知面板
  - [x] 显示通知10秒后，自动关闭通知面板

- 提示系统
  - [x] 状态栏中间显示提示信息
  - [x] 显示提示个知识点10秒后，自动清除状态栏中间显示的提示信息

- 文件保存
  - [x] 系统文件保存时，需要二次确认

- 快捷键
  - [x] 支持自定义按键绑定