import random

def guess_number():
    number = random.randint(1,10)
    guess = 0
    cnt = 0
    max_times = 5
    
    while guess != number:
        cnt += 1
        guess = int(input("请输入数字:"))
        if guess == number:
            print("正确")
        elif guess < number:
            print("猜测数字偏小")
        elif guess > number:
            print("猜测数字偏大")
        if cnt >= max_times:
            print("已经猜测五次，游戏结束")
            break
    print("循环结束")
    
if __name__ == "__main__":
    guess_number()