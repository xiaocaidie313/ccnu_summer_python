---
name: date-countdown
description: 日期倒计时管理工具，支持多事件追踪、多格式输出和持久化存储。当用户需要创建倒计时、查看距离某日期还有多少天、管理多个倒计时事件、或生成倒计时可视化页面(终端/HTML)时使用。
---

# 日期倒计时 Skill

多事件倒计时管理工具，支持持久化存储和多格式输出。

## 目录结构

```
date-countdown/
+-- SKILL.md                    <-- 本文件（核心指令）
+-- scripts/
|   +-- date_countdown.py       <-- 核心引擎 + 命令行入口
|   +-- init_skill.py           <-- 项目初始化辅助工具
+-- reference/
|   +-- usage_guide.md          <-- 完整使用文档
+-- assets/
    +-- template_config.json    <-- 配置文件模板
```

## 工作流程

### 1. 创建新的倒计时项目

```bash
python scripts/date_countdown.py init -c countdown.json
```

### 2. 添加事件

```bash
python scripts/date_countdown.py add "事件名称" "YYYY-MM-DD" -c countdown.json -g 分类 -d "描述" -t 标签1 标签2
```

### 3. 查看倒计时

```bash
python scripts/date_countdown.py show -c countdown.json                    # 只显示进行中的事件
python scripts/date_countdown.py show -c countdown.json -a                 # 显示全部（含已过期）
python scripts/date_countdown.py show -c countdown.json -f html -o out.html # 导出 HTML
```

### 4. 删除事件

```bash
python scripts/date_countdown.py remove "事件名称" -c countdown.json
```

## 配置文件格式

参考 `assets/template_config.json` 模板文件。每个事件需要填写 `name`（事件名）和 `target_date`（目标日期，格式 YYYY-MM-DD）。

## 参考资料

加载 `reference/usage_guide.md` 获取详细的命令行参数说明、日期格式规则和输出格式（终端/HTML）对照。