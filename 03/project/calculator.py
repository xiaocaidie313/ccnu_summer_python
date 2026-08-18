# 用类和继承实现计算器
# 知识点: class, __init__, 继承(super()), 方法重写(override), 多态


class Calculator:
    """基础计算器 (父类)
    支持: 加减乘除
    """

    def __init__(self, name="基础计算器"):
        self.name = name
        self.history = []  # 记录计算历史

    def add(self, a, b):
        """加法"""
        result = a + b
        self._save_history(f"{a} + {b} = {result}")
        return result

    def subtract(self, a, b):
        """减法"""
        result = a - b
        self._save_history(f"{a} - {b} = {result}")
        return result

    def multiply(self, a, b):
        """乘法"""
        result = a * b
        self._save_history(f"{a} * {b} = {result}")
        return result

    def divide(self, a, b):
        """除法"""
        if b == 0:
            print("错误: 除数不能为零!")
            return None
        result = a / b
        self._save_history(f"{a} / {b} = {result}")
        return result

    def _save_history(self, record):
        """保存计算记录"""
        self.history.append(record)

    def show_history(self):
        """显示历史记录"""
        if not self.history:
            print("暂无计算记录。")
            return
        print(f"\n--- {self.name} 历史记录 ---")
        for i, record in enumerate(self.history, 1):
            print(f"  {i}. {record}")
        print()

    def show_menu(self):
        """显示菜单 (子类可重写来扩展)"""
        print("\n可用操作:")
        print("  1. 加法")
        print("  2. 减法")
        print("  3. 乘法")
        print("  4. 除法")
        print("  5. 查看历史记录")
        print("  0. 退出")

    def calculate(self, choice, a, b):
        """根据选择执行计算 (子类可重写来扩展)"""
        if choice == "1":
            return self.add(a, b)
        elif choice == "2":
            return self.subtract(a, b)
        elif choice == "3":
            return self.multiply(a, b)
        elif choice == "4":
            return self.divide(a, b)
        else:
            return None


class ScientificCalculator(Calculator):
    """科学计算器 (子类)
    继承基础计算器, 新增: 幂运算, 取余, 阶乘
    """

    def __init__(self):
        # 调用父类的 __init__
        super().__init__(name="科学计算器")

    def power(self, a, b):
        """幂运算: a 的 b 次方"""
        result = a ** b
        self._save_history(f"{a} ^ {b} = {result}")
        return result

    def mod(self, a, b):
        """取余"""
        if b == 0:
            print("错误: 除数不能为零!")
            return None
        result = a % b
        self._save_history(f"{a} % {b} = {result}")
        return result

    def factorial(self, n):
        """阶乘: n!"""
        if n < 0:
            print("错误: 负数没有阶乘!")
            return None
        result = 1
        for i in range(1, int(n) + 1):
            result *= i
        self._save_history(f"{int(n)}! = {result}")
        return result

    # 重写父类的 show_menu, 扩展更多选项
    def show_menu(self):
        """重写菜单: 在父类基础上新增选项"""
        print("\n可用操作:")
        print("  1. 加法")
        print("  2. 减法")
        print("  3. 乘法")
        print("  4. 除法")
        print("  5. 幂运算 (a^b)")
        print("  6. 取余 (a%b)")
        print("  7. 阶乘 (n!)")
        print("  8. 查看历史记录")
        print("  0. 退出")

    # 重写 calculate, 处理新增的操作
    def calculate(self, choice, a, b=None):
        """重写: 扩展计算功能"""
        # 先尝试父类的四则运算
        if choice in ["1", "2", "3", "4"]:
            return super().calculate(choice, a, b)
        elif choice == "5":
            return self.power(a, b)
        elif choice == "6":
            return self.mod(a, b)
        elif choice == "7":
            return self.factorial(a)
        else:
            return None


def run_calculator(calc):
    """通用的计算器运行函数 (体现多态: 传入不同计算器对象, 行为不同)"""
    print(f"\n{'=' * 30}")
    print(f"  欢迎使用 [{calc.name}]")
    print(f"{'=' * 30}")

    while True:
        calc.show_menu()
        choice = input("\n请选择操作: ").strip()

        if choice == "0":
            print("感谢使用, 再见!")
            break

        # 查看历史记录
        if (isinstance(calc, ScientificCalculator) and choice == "8") or \
           (not isinstance(calc, ScientificCalculator) and choice == "5"):
            calc.show_history()
            continue

        # 阶乘只需要一个数
        if isinstance(calc, ScientificCalculator) and choice == "7":
            try:
                n = float(input("请输入一个非负整数: "))
                result = calc.calculate(choice, n)
            except ValueError:
                print("输入错误, 请输入数字!")
                continue
        else:
            try:
                a = float(input("请输入第一个数: "))
                b = float(input("请输入第二个数: "))
                result = calc.calculate(choice, a, b)
            except ValueError:
                print("输入错误, 请输入数字!")
                continue

        if result is not None:
            print(f"结果: {result}")


def main():
    """主函数: 选择计算器类型"""
    print("请选择计算器类型:")
    print("  1. 基础计算器 (加减乘除)")
    print("  2. 科学计算器 (加减乘除 + 幂运算/取余/阶乘)")

    choice = input("你的选择: ").strip()

    if choice == "1":
        calc = Calculator()           # 创建父类对象
    elif choice == "2":
        calc = ScientificCalculator() # 创建子类对象
    else:
        print("无效选择!")
        return

    # 多态: 同一个函数, 传入不同对象, 表现不同
    run_calculator(calc)


if __name__ == "__main__":
    main()
