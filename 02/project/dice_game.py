import random


def roll_dice():
    """模拟掷一个骰子，返回 1~6 的随机数"""
    return random.randint(1, 6)


def show_dice(number):
    """用字符画展示骰子点数"""
    dice_art = {
        1: ["+-------+", "|       |", "|   o   |", "|       |", "+-------+"],
        2: ["+-------+", "| o     |", "|       |", "|     o |", "+-------+"],
        3: ["+-------+", "| o     |", "|   o   |", "|     o |", "+-------+"],
        4: ["+-------+", "| o   o |", "|       |", "| o   o |", "+-------+"],
        5: ["+-------+", "| o   o |", "|   o   |", "| o   o |", "+-------+"],
        6: ["+-------+", "| o   o |", "| o   o |", "| o   o |", "+-------+"],
    }
    for line in dice_art[number]:
        print(line)


def play_round(round_num):
    """进行一轮骰子对决，返回胜者 ('player' / 'computer' / 'draw')"""
    input(f"\n--- 第 {round_num} 轮 --- 按回车掷骰子...")

    player_dice = roll_dice()
    computer_dice = roll_dice()

    print(f"\n[你的骰子] 点数: {player_dice}")
    show_dice(player_dice)
    print(f"\n[电脑骰子] 点数: {computer_dice}")
    show_dice(computer_dice)

    if player_dice > computer_dice:
        print(">> 这一轮你赢了!")
        return "player"
    elif player_dice < computer_dice:
        print(">> 这一轮电脑赢了!")
        return "computer"
    else:
        print(">> 平局! 这一轮不算, 重新来!")
        return "draw"


def play_game():
    """一局完整的三局两胜骰子大战"""
    print("\n*** 骰子大战开始! 三局两胜! ***")

    player_score = 0
    computer_score = 0
    round_num = 0

    # 三局两胜：有一方先得 2 分就结束
    while player_score < 2 and computer_score < 2:
        round_num += 1
        result = play_round(round_num)

        if result == "player":
            player_score += 1
        elif result == "computer":
            computer_score += 1
        # 如果是平局 (draw)，分数不变，继续循环

        print(f"[比分] 你: {player_score}  电脑: {computer_score}")

    # 判定最终胜负
    print("\n========== 最终结果 ==========")
    if player_score > computer_score:
        print(f"恭喜你以 {player_score}:{computer_score} 赢得了比赛!")
    else:
        print(f"很遗憾, 电脑以 {computer_score}:{player_score} 赢了...")
    print("==============================")


def main():
    """主函数：支持多局游戏"""
    print("=" * 30)
    print("   欢迎来到 [骰子大战]")
    print("   规则: 你和电脑各掷骰子")
    print("   点数大的赢, 三局两胜!")
    print("=" * 30)

    while True:
        play_game()

        choice = input("\n再来一局吗? (y/n): ").strip().lower()
        if choice == "y":
            continue
        else:
            print("感谢游玩, 下次再见!")
            break


if __name__ == "__main__":
    main()
