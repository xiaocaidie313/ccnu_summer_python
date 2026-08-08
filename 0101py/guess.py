import random

def guess_number():
    target = random.randint(1, 100)
    print("=== 猜数字小游戏 ===")
    count = 0
    while True:
        try:
            num = int(input("请输入1-100的整数："))
            count += 1
            if num == target:
                print(f"恭喜猜对！答案是{target}，共猜了{count}次")
                break
            elif num > target:
                print("猜大了，再小一点")
            else:
                print("猜小了，再大一点")
        except ValueError:
            print("请输入有效数字")

if __name__ == "__main__":
    guess_number()
