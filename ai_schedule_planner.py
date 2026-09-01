"""
Python训练营AI Skill作业：AI作息规划小助手
"""
class ScheduleAISkill:
    def __init__(self):
        self.standard_dict = {
            "学习": {"最少时长": 2, "最长时长": 6, "提示": "每学习45分钟休息10分钟效率更高"},
            "运动": {"最少时长": 0.5, "最长时长": 2, "提示": "建议饭后一小时开展运动"},
            "娱乐": {"最少时长": 0.5, "最长时长": 3, "提示": "睡前减少电子娱乐保护睡眠"},
            "睡眠": {"最少时长": 7, "最长时长": 9, "提示": "尽量23点前入睡"}
        }

    def check_plan(self, item_name, hour_num):
        try:
            hour = float(hour_num)
        except ValueError:
            return "输入格式错误，请输入数字时长"
        data = self.standard_dict[item_name]
        if hour < data["最少时长"]:
            return f"规划时长偏少，每日至少建议{data['最少时长']}小时。小贴士：{data['提示']}"
        elif hour > data["最长时长"]:
            return f"规划时长超标，每日不建议超过{data['最长时长']}小时。小贴士：{data['提示']}"
        else:
            return "作息规划时长合理，方案合格"

    def run_task(self):
        print("==== AI作息规划系统启动 ====")
        print("可选项目：学习、运动、娱乐、睡眠，输入quit退出程序")
        while True:
            activity = input("\n请输入规划项目：").strip()
            if activity == "quit":
                print("程序结束，作业完成")
                break
            if activity not in self.standard_dict:
                print("项目名称错误，请重新输入")
                continue
            time_input = input("填写每日时长(小时)：")
            print(self.check_plan(activity, time_input))

if __name__ == "__main__":
    obj = ScheduleAISkill()
    obj.run_task()
