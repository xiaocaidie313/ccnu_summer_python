# 父类：计算器
class Calculator:
    def __init__(self):
        self.result = 0

    def show_result(self):
        print(f"计算结果 = {self.result}")

    def calculate(self):
        print("请在子类中重写 calculate 方法")


# 加法子类
class Add(Calculator):
    def __init__(self, num_list):
        super().__init__()
        self.nums = num_list

    def calculate(self):
        self.result = sum(self.nums)


# 减法子类
class Sub(Calculator):
    def __init__(self, n1, n2):
        super().__init__()
        self.num1 = n1
        self.num2 = n2

    def calculate(self):
        self.result = self.num1 - self.num2


# 乘法子类
class Mul(Calculator):
    def __init__(self, num_list):
        super().__init__()
        self.nums = num_list

    def calculate(self):
        self.result = 1
        for n in self.nums:
            self.result *= n


# 除法子类
class Div(Calculator):
    def __init__(self, n1, n2):
        super().__init__()
        self.num1 = n1
        self.num2 = n2

    def calculate(self):
        if self.num2 == 0:
            print("错误：除数不能为0")
            self.result = None
        else:
            self.result = self.num1 / self.num2


# 交互菜单
while True:
    print("\n===== 计算器菜单 =====")
    print("1.加法（多个数字，空格隔开）")
    print("2.减法（输入两个数字）")
    print("3.乘法（多个数字，空格隔开）")
    print("4.除法（输入两个数字）")
    print("-1.退出程序")
    choice = input("请输入你的选择：")

    if choice == "-1":
        print("程序退出")
        break

    elif choice == "1":
        data = list(map(float, input("输入多个数字，空格分隔：").split()))
        calc = Add(data)
        calc.calculate()
        calc.show_result()

    elif choice == "2":
        a = float(input("输入第一个数字："))
        b = float(input("输入第二个数字："))
        calc = Sub(a, b)
        calc.calculate()
        calc.show_result()

    elif choice == "3":
        data = list(map(float, input("输入多个数字，空格分隔：").split()))
        calc = Mul(data)
        calc.calculate()
        calc.show_result()

    elif choice == "4":
        a = float(input("输入被除数："))
        b = float(input("输入除数："))
        calc = Div(a, b)
        calc.calculate()
        calc.show_result()

    else:
        print("输入选项无效，请重新选择")
