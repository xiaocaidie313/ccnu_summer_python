# 简易计算器小demo
def calc(a, b, op):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        return a / b if b != 0 else "除数不能为0"
    else:
        return "运算符错误"

if __name__ == "__main__":
    num1 = float(input("输入第一个数字："))
    opt = input("输入运算符(+ - * /)：")
    num2 = float(input("输入第二个数字："))
    res = calc(num1, num2, opt)
    print(f"结果：{res}")
