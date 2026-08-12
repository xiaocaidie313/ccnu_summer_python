import random

CHOICES = {
    "1": "石头",
    "2": "剪刀",
    "3": "布"
}

# key 可以战胜 value
WIN_RULES = {
    "石头": "剪刀",
    "剪刀": "布",
    "布": "石头"
}


def play_game():
    """运行石头剪刀布小游戏。"""
    player_score = 0
    computer_score = 0

    print("=" * 36)
    print("      石头剪刀布小游戏")
    print("=" * 36)
    print("输入 1 = 石头，2 = 剪刀，3 = 布")
    print("输入 q 可以提前退出游戏")
    print("先得到 3 分的一方获胜！")

    while player_score < 3 and computer_score < 3:
        print("\n当前比分：你 {} : {} 电脑".format(player_score, computer_score))
        player_input = input("请选择 1/2/3：").strip().lower()

        if player_input == "q":
            print("你提前结束了游戏。")
            return

        if player_input not in CHOICES:
            print("输入有误，请输入 1、2、3 或 q。")
            continue

        player_choice = CHOICES[player_input]
        computer_choice = random.choice(list(CHOICES.values()))

        print("你出了：{}".format(player_choice))
        print("电脑出了：{}".format(computer_choice))

        if player_choice == computer_choice:
            print("这一局是平局！")
        elif WIN_RULES[player_choice] == computer_choice:
            player_score += 1
            print("这一局你赢了！")
        else:
            computer_score += 1
            print("这一局电脑赢了！")

    print("\n" + "=" * 36)
    if player_score == 3:
        print("恭喜你，最终获胜！")
    else:
        print("电脑获胜，再接再厉！")

    print("最终比分：你 {} : {} 电脑".format(player_score, computer_score))
    print("=" * 36)


def main():
    while True:
        play_game()
        again = input("\n是否再来一局？(y/n)：").strip().lower()
        if again != "y":
            print("游戏结束，谢谢参与！")
            break


if __name__ == "__main__":
    main()
