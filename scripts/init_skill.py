#!/usr/bin/env python3
"""初始化日期倒计时项目配置。"""

import json, os, sys, argparse

TEMPLATE = {
    "events": [
        {
            "name": "示例事件",
            "target_date": "2026-12-31",
            "description": "这是一个示例倒计时",
            "category": "默认",
            "tags": ["示例"]
        }
    ]
}

def init_project(path, force=False):
    """创建配置文件。"""
    if os.path.exists(path) and not force:
        print(f"配置文件已存在: {path}（使用 --force 强制覆盖）")
        sys.exit(1)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(TEMPLATE, f, ensure_ascii=False, indent=2)
    print(f"配置文件已创建: {path}")

if __name__ == "__main__":
    p = argparse.ArgumentParser(description="初始化倒计时项目配置")
    p.add_argument("-o", "--output", default="countdown.json", help="输出文件路径")
    p.add_argument("-f", "--force", action="store_true", help="强制覆盖已有文件")
    args = p.parse_args()
    init_project(args.output, args.force)