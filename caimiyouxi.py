import random

def play_caimiyouxi():
    while True:
        print("欢迎来到猜数字游戏！")
        print("我已经选择了一个1到100之间的数字。")
        print("你有7次机会来猜这个数字。")
        print("你准备好了吗？让我们开始吧！")
        print("请输入Yes开始游戏或输入No退出游戏。")
        choice = input().lower()#lower()方法将输入转换为小写字母，以便用户可以输入"Yes"、"yes"、"No"或"no"。
        if choice == "yes":
            print("好的，让我们开始游戏！")
            print("请输入你猜测的数字：")
            random_number = random.randint(1, 100)#randint()方法生成一个1到100之间的随机整数。
            while True:#while True循环用于无限循环，直到用户猜对数字或用完所有机会。
                try:#try用于捕获用户输入的异常情况，如果用户输入的不是整数，则会抛出ValueError异常。
                    guess = int(input())    #把输入的字符串转换为整数类型。
                    break#此处的break语句用于跳出while True循环，继续执行后续代码。
                except ValueError:
            attempts = 1#attempts变量用于记录用户已经猜了多少次。
            max_attempts = 7#max_attempts变量用于记录用户最多可以猜多少次。
            while guess != random_number and attempts <= max_attempts:#while循环用于用户猜对数字或用完所有机会。
                if guess < random_number:
                    print("太小了，再试一次！")
                else:
                    print("太大了，再试一次！")
                attempts += 1#每次输入次数加一
                if attempts < max_attempts:
                    print("请输入你猜测的数字：")
                    while True:
                        try:
                            guess = int(input())
                            break
                        except ValueError:
                            print("请输入一个有效的整数。")
            if guess == random_number:
                print("恭喜你，猜对了！")
                print("还剩下", max_attempts - attempts, "次机会。")
            else:
                print("很遗憾，你没有猜对。正确答案是：", random_number)
        elif choice == "no":
            print("游戏已退出")
            break
        else:
            print("输入无效，请输入Yes或No。")
if __name__ == "__main__":
        play_caimiyouxi()
