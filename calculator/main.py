from calculator import *
def main():
    print("================")
    print("面向对象计算器")
    print("================")
    a=float(input("请输入第一个数字："))
    b=float(input("请输入第二个数字："))
    print("""
请选择计算方式：
1.加法
2.减法
3.乘法
4.除法
""")

    choice=input("请输入编号：")

    if choice=="1":

        calculator=AddCalculator()
    elif choice=="2":

        calculator=SubCalculator()
    elif choice=="3":

        calculator=MulCalculator()
    elif choice=="4":

        calculator=DivCalculator()
    else:

        print("输入错误")

        return

    result=calculator.calculate(a,b)
    print("计算结果：",result)
if __name__=="__main__":

    main()