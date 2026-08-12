import random

def main():
    print("石头剪刀布游戏！")
    win = 0
    lose = 0
    draw = 0

    while True:
        print("\n请选择：0石头，1剪刀，2布")
        guess = int(input("请输入0/1/2："))
        computer = random.randint(0, 2)

        # 打印双方出拳
        if guess == 0:
            my_choice = "石头"
        elif guess == 1:
            my_choice = "剪刀"
        else:
            my_choice = "布"

        if computer == 0:
            com_choice = "石头"
        elif computer == 1:
            com_choice = "剪刀"
        else:
            com_choice = "布"

        print("你出的是：", my_choice)
        print("电脑出的是：", com_choice)

        # 判断胜负
        if guess == computer:
            print("平局！")
            draw = draw + 1
        elif (guess == 0 and computer == 1) or (guess == 1 and computer == 2) or (guess == 2 and computer == 0):
            print("恭喜，你赢了！")
            win = win + 1
        else:
            print("很遗憾，你输了！")
            lose = lose + 1

        print("当前战绩：赢", win, " 输", lose, " 平", draw)

        is_continue = int(input("继续玩吗？1继续，0退出："))
        if is_continue == 0:
            print("游戏结束！")
            break


if __name__ == "__main__":
    main()
