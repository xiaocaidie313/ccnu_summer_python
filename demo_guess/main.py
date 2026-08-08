"""
猜数字小游戏 AI生成demo 暑期Python作业
"""
import random

def main():
    answer = random.randint(1, 100)
    print("====猜数字游戏开始====")
    print("我想好了1‑100之间一个数字，请你来猜！")
    count = 0
    while True:
        try:
            user_input = int(input("请输入你猜测的数字："))
            count += 1
            if user_input > answer:
                print("猜大了，再试试！")
            elif user_input < answer:
                print("猜小了，再试试！")
            else:
                print(f"恭喜！猜对啦！一共猜了{count}次")
                break
        except ValueError:
            print("请输入合法数字！")

if __name__ == "__main__":
    main()
