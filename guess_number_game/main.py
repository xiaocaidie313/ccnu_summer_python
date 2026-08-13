import random
def guess_game():
    # 随机生成1~100之间的数字
    target_number = random.randint(1, 100)
    # 最大猜测次数
    max_times =6
    # 已猜次数
    count = 0
    # 设置猜测范围
    low = 1
    high = 100

    print("======================")
    print("     猜数字小游戏")
    print("======================")
    print("系统已经生成一个1~100之间的数字")
    print("你有5次机会猜中它")
    print()

    while count < max_times:
        count += 1
        guess = int(
            input(
                f"第{count}次猜测，请输入数字({low}~{high})："
            )
        )
        # 判断输入是否在范围内
        if guess < low or guess > high:
            print("请输入范围内的数字！")
            count -= 1
            continue
        # 猜中
        if guess == target_number:
            print()
            print("🎉 恭喜你猜中了！")
            print("答案就是：", target_number)
            print("你一共猜了", count, "次")
            break
        # 猜小
        elif guess < target_number:
            print("猜小了！")
            low = guess
        # 猜大
        else:
            print("猜大了！")
            high = guess
        print(
            f"提示：答案在 {low} 到 {high} 之间"
        )

        print()

    else:
        print()
        print("很遗憾，你失败了！")
        print("正确答案是：", target_number)

if __name__ == "__main__":
    guess_game()