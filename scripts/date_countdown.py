#!/usr/bin/env python3
"""
日期倒计时 —— 多事件倒计时管理工具
功能: 添加/删除/查看倒计时事件，支持终端彩色输出和HTML导出
用法:
    python date_countdown.py init                      # 初始化配置
    python date_countdown.py add "事件" "2026-12-31"    # 添加事件
    python date_countdown.py show                       # 查看进行中的
    python date_countdown.py show -a                    # 查看全部(含过期)
    python date_countdown.py show -f html -o out.html   # 导出HTML
    python date_countdown.py remove "事件"              # 删除事件
"""

import json, sys, os, argparse
from datetime import datetime
from html import escape


class CountdownEvent:
    """单个倒计时事件"""
    def __init__(self, name, target_date, description="", category="默认", tags=None):
        self.name = name
        self.target_date = target_date
        self.description = description
        self.category = category
        self.tags = tags or []

    def target_datetime(self):
        fmt = "%Y-%m-%d %H:%M:%S" if " " in self.target_date else "%Y-%m-%d"
        return datetime.strptime(self.target_date, fmt)

    def remaining(self, now=None):
        if now is None:
            now = datetime.now()
        delta = self.target_datetime() - now
        total = int(delta.total_seconds())
        if total <= 0:
            return None
        days, rem = divmod(total, 86400)
        hours, rem = divmod(rem, 3600)
        minutes, seconds = divmod(rem, 60)
        return {"days": days, "hours": hours, "minutes": minutes, "seconds": seconds, "total_seconds": total}

    def to_dict(self):
        return {"name": self.name, "target_date": self.target_date,
                "description": self.description, "category": self.category, "tags": self.tags}

    @staticmethod
    def from_dict(d):
        return CountdownEvent(**d)


# ---------- 数据读写 ----------

def load_events(path):
    with open(path, "r", encoding="utf-8") as f:
        return [CountdownEvent.from_dict(e) for e in json.load(f).get("events", [])]

def save_events(events, path):
    with open(path, "w", encoding="utf-8") as f:
        json.dump({"events": [e.to_dict() for e in events]}, f, ensure_ascii=False, indent=2)

def active_events(events, now=None):
    if now is None:
        now = datetime.now()
    return sorted([e for e in events if e.remaining(now)], key=lambda e: e.remaining(now)["total_seconds"])

def expired_events(events, now=None):
    if now is None:
        now = datetime.now()
    return sorted([e for e in events if not e.remaining(now)], key=lambda e: e.target_datetime(), reverse=True)


# ---------- 格式化 ----------

def fmt_duration(rem):
    parts = []
    if rem["days"]:
        parts.append(f"{rem['days']}天")
    parts.append(f"{rem['hours']:02d}时{rem['minutes']:02d}分{rem['seconds']:02d}秒")
    return " ".join(parts)


def terminal_show(events, show_all=False):
    now = datetime.now()
    active = active_events(events, now)
    expired = expired_events(events, now)
    lines = [f"=== 日期倒计时 ===", f"当前时间: {now.strftime('%Y-%m-%d %H:%M:%S')}", ""]
    if not active:
        lines.append("暂无进行中的倒计时事件。")
        if expired:
            lines.append(f"（有 {len(expired)} 个已过期事件，使用 -a 查看）")
        return "\n".join(lines)
    for ev in active:
        rem = ev.remaining(now)
        lines.append(f"  > {ev.name} [{ev.category}]" + (f" - {ev.description}" if ev.description else ""))
        lines.append(f"    剩余: {fmt_duration(rem)}")
        lines.append(f"    目标: {ev.target_date}")
        if ev.tags:
            lines.append(f"    标签: {', '.join(ev.tags)}")
        lines.append("")
    if show_all and expired:
        lines.append("-- 以下为已过期事件 --")
        for ev in expired:
            lines.append(f"  X {ev.name} [{ev.category}] -> {ev.target_date}")
    return "\n".join(lines)


def html_show(events, show_all=False):
    now = datetime.now()
    active = active_events(events, now)
    expired = expired_events(events, now)
    rows = []
    for ev in active:
        rem = ev.remaining(now)
        css = "urgent" if rem["days"] == 0 else ("soon" if rem["days"] <= 7 else "safe")
        tags_html = "".join('<span class="tag">' + escape(t) + '</span>' for t in ev.tags) if ev.tags else "-"
        rows.append(
            '<tr class="' + css + '">'
            '<td><b>' + escape(ev.name) + '</b></td>'
            '<td>' + escape(ev.category) + '</td>'
            '<td>' + (escape(ev.description) if ev.description else "-") + '</td>'
            '<td>' + fmt_duration(rem) + '</td>'
            '<td>' + escape(ev.target_date) + '</td>'
            '<td>' + tags_html + '</td></tr>')
    if show_all:
        for ev in expired:
            rows.append(
                '<tr class="expired"><td><s>' + escape(ev.name) + '</s></td>'
                '<td>' + escape(ev.category) + '</td>'
                '<td>' + (escape(ev.description) if ev.description else "-") + '</td>'
                '<td>已过期</td><td>' + escape(ev.target_date) + '</td><td>-</td></tr>')
    css = """*{margin:0;padding:0;box-sizing:border-box}body{font-family:"Microsoft YaHei",sans-serif;max-width:900px;margin:2rem auto;padding:0 1rem;background:#0d1117;color:#c9d1d9}h1{color:#58a6ff;margin-bottom:.5rem}.subtitle{color:#8b949e;margin-bottom:1.5rem;font-size:.9rem}table{width:100%;border-collapse:collapse}th,td{padding:12px 16px;border-bottom:1px solid #30363d}th{background:#161b22;color:#8b949e;font-weight:600}tr.safe{background:#0a2f1f}tr.soon{background:#2f2a0a}tr.urgent{background:#3f0a0a;font-weight:700}tr.expired{opacity:.4}.tag{display:inline-block;background:#30363d;color:#8b949e;padding:2px 8px;border-radius:10px;font-size:.75rem;margin-right:4px}.footer{margin-top:2rem;padding-top:1rem;border-top:1px solid #21262d;font-size:.75rem;color:#484f58}"""
    return (f'<!DOCTYPE html>\n<html lang="zh-CN">\n<head>\n<meta charset="UTF-8">\n'
            f'<title>日期倒计时</title>\n<style>{css}</style>\n</head>\n<body>\n'
            f'<h1>日期倒计时</h1>\n<p class="subtitle">生成时间: {now.strftime("%Y-%m-%d %H:%M:%S")}</p>\n'
            f'<table><thead><tr><th>事件</th><th>分类</th><th>描述</th><th>剩余时间</th><th>目标日期</th><th>标签</th></tr></thead>\n'
            f'<tbody>\n{"".join(rows)}\n</tbody></table>\n'
            f'<p class="footer">由 date_countdown skill 自动生成</p>\n</body>\n</html>')


# ---------- CLI ----------

def main():
    parser = argparse.ArgumentParser(description="日期倒计时管理工具")
    sub = parser.add_subparsers(dest="cmd")

    p_show = sub.add_parser("show", help="显示倒计时（默认只看进行中的）")
    p_show.add_argument("-c", "--config", default="countdown.json", help="配置文件路径")
    p_show.add_argument("-a", "--all", action="store_true", help="显示全部事件（含已过期）")
    p_show.add_argument("-f", "--format", choices=["terminal","text","html"], default="terminal")
    p_show.add_argument("-o", "--output", default=None, help="输出到文件（html推荐用此参数）")

    p_add = sub.add_parser("add", help="添加事件")
    p_add.add_argument("name", help="事件名称")
    p_add.add_argument("target_date", help="目标日期 YYYY-MM-DD 或 YYYY-MM-DD HH:MM:SS")
    p_add.add_argument("-d", "--description", default="")
    p_add.add_argument("-g", "--category", default="默认")
    p_add.add_argument("-t", "--tags", nargs="*", default=[])
    p_add.add_argument("-c", "--config", default="countdown.json")

    p_rm = sub.add_parser("remove", help="删除事件")
    p_rm.add_argument("name")
    p_rm.add_argument("-c", "--config", default="countdown.json")

    p_init = sub.add_parser("init", help="初始化配置文件")
    p_init.add_argument("-c", "--config", default="countdown.json")

    args = parser.parse_args()

    if args.cmd == "init":
        sample = {"events": [
            {"name": "春节", "target_date": "2027-02-06", "description": "农历新年", "category": "节日", "tags": ["传统节日"]},
            {"name": "期末考试", "target_date": "2026-12-25", "description": "高数期末", "category": "学习", "tags": ["考试"]},
            {"name": "生日", "target_date": "2026-09-15", "description": "好朋友生日", "category": "个人", "tags": ["生日"]}
        ]}
        save_events([CountdownEvent.from_dict(e) for e in sample["events"]], args.config)
        print(f"配置文件已创建: {args.config}")
        return

    if args.cmd == "show":
        if not os.path.exists(args.config):
            print(f"配置文件不存在: {args.config}，请先运行 init")
            sys.exit(1)
        events = load_events(args.config)
        if args.format == "html":
            output = html_show(events, args.all)
        elif args.format == "terminal":
            output = terminal_show(events, args.all)
        else:
            now = datetime.now()
            lines = []
            for ev in active_events(events, now):
                lines.append(f"{ev.name} [{ev.category}] {fmt_duration(ev.remaining(now))} -> {ev.target_date}")
            if args.all:
                for ev in expired_events(events, now):
                    lines.append(f"{ev.name} [{ev.category}] 已过期 -> {ev.target_date}")
            output = "\n".join(lines) if lines else "暂无进行中的事件。"
        if args.output:
            with open(args.output, "w", encoding="utf-8") as f:
                f.write(output)
            print(f"已保存: {args.output}")
        else:
            print(output)

    elif args.cmd == "add":
        events = load_events(args.config) if os.path.exists(args.config) else []
        events.append(CountdownEvent(args.name, args.target_date, args.description, args.category, args.tags))
        save_events(events, args.config)
        print(f"已添加: {args.name}")

    elif args.cmd == "remove":
        events = load_events(args.config)
        new_events = [e for e in events if e.name != args.name]
        if len(new_events) == len(events):
            print(f"未找到: {args.name}")
        else:
            save_events(new_events, args.config)
            print(f"已删除: {args.name}")

    else:
        parser.print_help()


if __name__ == "__main__":
    main()