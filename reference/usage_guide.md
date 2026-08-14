# 日期倒计时 Skill —— 使用指南

## 概述

日期倒计时是一个多事件倒计时管理工具，支持持久化存储、多种输出格式。

**默认只显示进行中的事件**，已过期的事件不会出现。如需查看全部（含已过期），使用 `-a` 参数。

## 快速开始

### 1. 初始化配置文件

```bash
python scripts/init_skill.py -o countdown.json
```

生成包含示例事件的 JSON 配置文件。

### 2. 查看倒计时

```bash
# 终端彩色输出（默认：只显示进行中的事件）
python scripts/countdown.py show -c countdown.json

# 显示全部（含已过期的）
python scripts/countdown.py show -c countdown.json -a

# 纯文本输出
python scripts/countdown.py show -c countdown.json -f text

# 导出 HTML（务必使用 -o 参数，避免中文乱码）
python scripts/countdown.py show -c countdown.json -f html -o countdown.html
```

### 3. 添加事件

```bash
python scripts/countdown.py add "春节" "2027-02-06" -g 节日 -d "农历新年" -t 传统节日 放假
```

### 4. 删除事件

```bash
python scripts/countdown.py remove "春节"
```

## 命令行参数速查

### show 子命令

| 参数 | 说明 |
|------|------|
| `-c` / `--config` | 配置文件路径（默认 countdown.json） |
| `-a` / `--all` | 显示全部事件，包括已过期的 |
| `-f` / `--format` | 输出格式：terminal / text / html |
| `-o` / `--output` | 输出到文件（html / text 格式推荐使用） |

### add 子命令

| 参数 | 说明 |
|------|------|
| `name` | 事件名称（必填） |
| `target_date` | 目标日期（必填） |
| `-d` / `--description` | 事件描述 |
| `-g` / `--category` | 分类名称（默认"默认"） |
| `-t` / `--tags` | 标签列表（可多个） |
| `-c` / `--config` | 配置文件路径 |

## 配置文件格式

```json
{
  "events": [
    {
      "name": "事件名称",
      "target_date": "2026-12-31",
      "description": "描述文字",
      "category": "分类名",
      "tags": ["标签1", "标签2"]
    }
  ]
}
```

### 日期格式说明

| 格式 | 示例 | 说明 |
|------|------|------|
| 仅日期 | `2026-12-31` | 精确到天 |
| 含时间 | `2026-12-31 18:00:00` | 精确到秒 |

## 输出颜色规则

| 颜色 | 含义 |
|------|------|
| 绿色 | 剩余超过 7 天 |
| 黄色 | 剩余 1-7 天 |
| 红色 | 剩余不足 1 天 |

## 脚本说明

| 文件 | 功能 |
|------|------|
| `countdown.py` | 核心引擎 + 命令行入口，支持 init / show / add / remove 四个子命令 |
| `init_skill.py` | 独立的项目初始化工具，快速生成 JSON 配置 |

## 注意事项

导出 HTML 时务必使用 `-o` 参数让 Python 直接写文件，不要使用 `> ` 重定向，否则中文会出现乱码。