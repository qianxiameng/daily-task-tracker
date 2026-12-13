# 每日任务打卡助手 (Daily Task Tracker)

一个零依赖的 Python 命令行小工具，帮助开发者管理每日重复任务（签到、学习、运动等），记录连续打卡天数，避免断签。

## 运行方式

python3 tracker.py add 签到
python3 tracker.py done 签到
python3 tracker.py list
python3 tracker.py stats

无需安装任何第三方库，Python 3.8+ 即可运行。数据保存在同目录的 tasks.json。

## 核心能力

- 添加/删除每日任务
- 每日打卡，自动计算连续天数
- 查看今日完成情况
- 统计总打卡次数

## 技术栈

- Python 3 标准库（argparse / json / datetime）
- 本地 JSON 文件持久化，无需数据库
