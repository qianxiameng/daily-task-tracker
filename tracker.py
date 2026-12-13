#!/usr/bin/env python3
import argparse, json, os
from datetime import date, timedelta

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tasks.json")

def load():
    if os.path.exists(DATA):
        with open(DATA, encoding="utf-8") as f:
            return json.load(f)
    return {}

def save(data):
    with open(DATA, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def streak(days):
    s = set(days); today = date.today(); n = 0
    cur = today if today.isoformat() in s else today - timedelta(days=1)
    while cur.isoformat() in s:
        n += 1; cur -= timedelta(days=1)
    return n

def main():
    p = argparse.ArgumentParser(description="每日任务打卡助手")
    sub = p.add_subparsers(dest="cmd", required=True)
    for name in ("add", "done", "remove"):
        sp = sub.add_parser(name); sp.add_argument("task")
    sub.add_parser("list"); sub.add_parser("stats")
    args = p.parse_args()
    data = load(); today = date.today().isoformat()
    if args.cmd == "add":
        data.setdefault(args.task, []); print("已添加任务：" + args.task)
    elif args.cmd == "remove":
        data.pop(args.task, None); print("已删除任务：" + args.task)
    elif args.cmd == "done":
        days = data.setdefault(args.task, [])
        if today in days: print(args.task + " 今天已打卡")
        else:
            days.append(today); print(args.task + " 打卡成功，连续 " + str(streak(days)) + " 天")
    elif args.cmd == "list":
        for task, days in data.items():
            mark = "[x]" if today in days else "[ ]"
            print(mark + " " + task + "（连续 " + str(streak(days)) + " 天）")
    elif args.cmd == "stats":
        for task, days in data.items():
            print(task + "：累计打卡 " + str(len(days)) + " 次，当前连续 " + str(streak(days)) + " 天")
    save(data)

if __name__ == "__main__":
    main()
