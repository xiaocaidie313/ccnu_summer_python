max_times =6
def treasure_hunt():
    import random
    target=random.randint(1,20)
    guess =0
    cnt =0
    while guess !=target:
        cnt=cnt+1
        guess =int(input("地图格子1-20，请输入你要搜寻的格子编号："))
        if cnt>=max_times:
            print(f"你已经搜寻了{cnt}次，寻宝失败！宝石藏在第{target}格。")
            break
            if guess ==target:
                print("挖到宝石！寻宝成功！")
                elif guess <target:
                    print("宝石在你当前位置的右边...")
                    elif guess >target:
                        print("宝石在你当前位置的左边...")
                        print("游戏循环结束")
                        if_name_=="_main_":
                            treasure_hunt()