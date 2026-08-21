# 猜数字小游戏 - 我的第一个AI编程作业
import random

print("=" * 35)
print("      🎯 欢迎来到猜数字游戏！")
print("=" * 35)

# 电脑随机生成一个1-100之间的数字
secret_number = random.randint(1, 100)
guess = None
attempts = 0

print("我已经想好了一个1-100之间的数字，你来猜猜看吧！")

while guess != secret_number:
    try:
        # 让玩家输入猜测的数字
        guess = int(input("请输入你猜的数字："))
        attempts += 1
        
        # 判断猜大了还是猜小了
        if guess < secret_number:
            print("📈 太小了，再大一点！")
        elif guess > secret_number:
            print("📉 太大了，再小一点！")
        else:
            print(f"\n🎉 恭喜你猜对了！答案就是 {secret_number}")
            print(f"🏆 你一共猜了 {attempts} 次")
    except ValueError:
        print("❌ 请输入有效的整数！")

print("游戏结束，谢谢参与！")