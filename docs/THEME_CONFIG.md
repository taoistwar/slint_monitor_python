# 主题配置说明

## 概述

项目现在支持从配置文件加载主题颜色，每个主题有独立的JSON配置文件。

## 配置文件位置

主题配置文件位于 `conf/` 目录下：

- **浅色主题**: `conf/theme/light.json`
- **暗色主题**: `conf/theme/dark.json`

## 配置文件格式

每个主题配置文件包含所有UI颜色定义，格式如下：

```json
{
  "window_background": "#ffffff",
  "editor_background": "#ffffff",
  "panel_background": "#f3f3f3",
  "sidebar_background": "#f3f3f3",
  "sidebar_header_foreground": "#616161",
  "activitybar_background": "#f3f3f3",
  "activitybar_active_background": "#e5e5e5",
  "activitybar_icon_active": "#007acc",
  "activitybar_icon_inactive": "#616161",
  "statusbar_background": "#007acc",
  "statusbar_foreground": "#ffffff",
  ...
}
```

## 如何修改主题

1. 打开对应的主题配置文件（`light.json` 或 `dark.json`）
2. 修改需要更改的颜色值（使用十六进制颜色格式，如 `#007acc`）
3. 保存文件
4. 重启应用程序即可看到新的主题颜色

## 可配置的颜色项

| 配置项 | 说明 |
|-------|------|
| `window_background` | 窗口背景色 |
| `editor_background` | 编辑器背景色 |
| `panel_background` | 面板背景色 |
| `sidebar_background` | 侧边栏背景色 |
| `sidebar_header_foreground` | 侧边栏标题前景色 |
| `activitybar_background` | 活动栏背景色 |
| `activitybar_active_background` | 活动栏激活背景色 |
| `activitybar_icon_active` | 活动栏图标激活色 |
| `activitybar_icon_inactive` | 活动栏图标非激活色 |
| `statusbar_background` | 状态栏背景色 |
| `statusbar_foreground` | 状态栏前景色 |
| `splitter_background` | 分割线背景色 |
| `splitter_hover_background` | 分割线悬停背景色 |
| `tab_active_background` | 标签页激活背景色 |
| `tab_inactive_background` | 标签页非激活背景色 |
| `tab_border` | 标签页边框色 |
| `tab_active_foreground` | 标签页激活前景色 |
| `tab_inactive_foreground` | 标签页非激活前景色 |
| `tab_close_hover_background` | 标签页关闭按钮悬停背景色 |
| `tab_close_icon_foreground` | 标签页关闭图标前景色 |
| `text_normal` | 普通文本色 |
| `text_muted` | 弱化文本色 |
| `text_extra_muted` | 极弱文本色 |
| `text_placeholder` | 占位符文本色 |
| `divider` | 分隔线颜色 |
| `search_input_background` | 搜索输入框背景色 |
| `search_input_border` | 搜索输入框边框色 |
| `search_input_placeholder` | 搜索输入框占位符色 |
| `search_option_checked_background` | 搜索选项选中背景色 |
| `search_option_checked_foreground` | 搜索选项选中前景色 |
| `search_option_foreground` | 搜索选项前景色 |

## 示例：修改编辑器背景色

要修改浅色主题的编辑器背景色：

1. 打开 `conf/theme/light.json`
2. 找到 `"editor_background": "#ffffff"`
3. 修改为你想要的颜色，例如 `"editor_background": "#f5f5f5"`
4. 保存文件并重启应用

## 技术实现

- **配置文件**: JSON格式，存储在 `conf/theme/light.json` 和 `conf/theme/dark.json`
- **加载模块**: `monitor/theme_config.py` 负责加载和解析主题配置
- **应用逻辑**: `main.py` 在应用启动时加载主题并应用到UI
- **UI定义**: `ui/theme.slint` 定义主题结构和当前主题选择逻辑

## 注意事项

1. 颜色值必须使用十六进制格式（如 `#ffffff` 或 `#fff`）
2. 修改配置文件后需要重启应用才能生效
3. 如果配置文件格式错误或不存在，系统会使用内置的默认值
4. 主题在运行时根据系统颜色方案（亮色/暗色）自动切换
