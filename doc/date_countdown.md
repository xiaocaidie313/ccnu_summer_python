# 日期倒计时 Skill

## 基本信息

| 项目 | 内容 |
|------|------|
| Skill 名称 | date_countdown（日期倒计时） |
| 作者 | 2024212043 |
| 语言 | Python 3 |
| 依赖 | 仅标准库（json, datetime, argparse, html） |

## 功能概述

多事件倒计时管理工具，支持添加/删除/查看倒计时事件，终端彩色输出和 HTML 网页导出。

**核心特性：**
- 支持多个倒计时事件同时管理
- 按剩余时间自动排序（紧急的排前面）
- 终端彩色输出：绿色(>7天)、黄色(1-7天)、红色(<1天)
- HTML 导出，带深色主题样式
- 数据持久化到 JSON 配置文件
- 默认只显示进行中的事件，已过期自动隐藏

## 使用方法

### 初始化

```bash
python date_countdown.py init
```
创建 `countdown.json` 配置文件，包含三个示例事件。

### 添加事件

```bash
python date_countdown.py add "事件名" "目标日期" -g 分类 -d "描述" -t 标签1 标签2
```

参数说明：

| 参数 | 必填 | 说明 | 示例 |
|------|------|------|------|
| name | 是 | 事件名称 | `"春节"` |
| target_date | 是 | 目标日期 | `"2027-02-06"` 或 `"2026-12-31 18:00:00"` |
| -g / --category | 否 | 分类（默认"默认"） | `-g 节日` |
| -d / --description | 否 | 描述文字 | `-d "农历新年"` |
| -t / --tags | 否 | 标签（可多个） | `-t 传统节日 放假` |

### 查看倒计时

```bash
python date_countdown.py show                  # 终端彩色输出（仅进行中）
python date_countdown.py show -a               # 显示全部（含已过期）
python date_countdown.py show -f html -o out.html  # 导出HTML网页
python date_countdown.py show -f text          # 纯文本输出
```

### 删除事件

```bash
python date_countdown.py remove "事件名"
```

## 调用示例

```bash
# 完整演示流程
python date_countdown.py init
python date_countdown.py add "春节" "2027-02-06" -g 节日 -d "农历新年" -t 传统节日
python date_countdown.py add "论文截止" "2026-10-15 23:59:00" -g 学习 -d "毕业论文" -t 紧急
python date_countdown.py show
python date_countdown.py show -f html -o 倒计时.html
python date_countdown.py remove "春节"
```

## 配置文件格式

```json
{
  "events": [
    {
      "name": "事件名称",
      "target_date": "2026-12-31",
      "description": "描述",
      "category": "分类",
      "tags": ["标签"]
    }
  ]
}
```

日期格式：`YYYY-MM-DD` 或 `YYYY-MM-DD HH:MM:SS`

## 输出效果

### 终端输出示例

```
=== 日期倒计时 ===
当前时间: 2026-08-09 16:56:05

  > 论文截止 [学习] - 毕业论文
    剩余: 66天 07时03分54秒
    目标: 2026-10-15 23:59:00
    标签: 紧急

  > 春节 [节日] - 农历新年
    剩余: 180天 07时03分54秒
    目标: 2027-02-06
    标签: 传统节日
```

### HTML 导出

深色主题网页，支持响应式布局，事件按紧急程度着色。

## 技术实现

- `CountdownEvent` 类封装单个事件的数据和剩余时间计算
- `load_events` / `save_events` 实现 JSON 持久化
- `active_events` / `expired_events` 实现事件筛选和排序
- `terminal_show` 生成终端 ANSI 彩色输出
- `html_show` 生成完整 HTML 页面（内联 CSS，无需外部文件）
- 使用 `html.escape` 防止 XSS
- 使用 `argparse` 提供命令行子命令接口

## 注意事项

1. 导出 HTML 时请使用 `-o` 参数，不要用 `>` 重定向（Windows 下会导致中文乱码）
2. 默认只显示进行中的事件，已过期的使用 `-a` 查看
3. 日期可以是仅日期或日期+时间两种格式