import random
import datetime

# 运势列表
fortunes = [
    "🌟 大吉：今天适合尝试新事物，会有意外收获！",
    "🍀 小吉：保持微笑，好运自然来敲门。",
    "🌤️ 中平：平稳的一天，适合整理计划和心情。",
    "⚡ 小凶：注意沟通语气，避免不必要的误会。",
    "🎉 大吉：贵人运爆棚，记得主动打招呼！",
    "📉 小凶：今天不宜做重大决定，先观察再行动。",
    "🌈 大吉：你的努力即将被看见，继续保持！",
    "😴 中平：精力一般，建议早点休息养精蓄锐。"
]

# 幸运色列表
colors = ["红色", "蓝色", "绿色", "黄色", "紫色", "白色", "黑色", "橙色"]

def get_today_fortune():
    today = datetime.date.today()
    # 用日期做种子，保证同一天运势固定（但每次运行其实随机，更好玩）
    fortune = random.choice(fortunes)
    color = random.choice(colors)
    
    print("=" * 35)
    print(f"   📅 {today}  今日运势")
    print("=" * 35)
    print(f"  {fortune}")
    print(f"  🎨 今日幸运色：{color}")
    print("=" * 35)

if __name__ == "__main__":
    get_today_fortune()
