# 这是一个简单的 Python 问候程序

def main():
    print("你好！我是你的 Python 小助手。")
    
    # 1. 获取用户输入
    name = input("请输入你的名字: ")
    
    # 2. 简单的逻辑判断
    if name:  # 如果用户输入了内容
        print(f"很高兴认识你，{name}！")
        print("祝你今天学习愉快！")
    else:     # 如果用户直接回车没输入
        print("看来你是个神秘人，那我就叫你‘朋友’吧！")
        print("祝你今天心情愉快！")

# 运行程序
if __name__ == "__main__":
    main()
