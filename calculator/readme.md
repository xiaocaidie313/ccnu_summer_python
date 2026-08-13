# 面向对象计算器

## 一、项目介绍
本项目使用 Python 面向对象编程思想实现一个简单的计算器。
项目通过抽象父类和继承机制，实现加法、减法、乘法和除法等基本运算。

## 二、主要功能
- 加法
- 减法
- 乘法
- 除法
- 除数为 0 的情况处理

## 三、面向对象设计
项目定义抽象父类 Calculator，并通过继承创建不同的计算器子类。
类结构如下：
Calculator
├── AddCalculator
├── SubCalculator
├── MulCalculator
└── DivCalculator
父类通过 calculate() 方法规定统一的计算接口。
各个子类继承 Calculator，并重写 calculate() 方法，实现不同的计算功能。

## 四、使用技术
- Python
- 类与对象
- 类继承
- 抽象类
- 抽象方法
- 方法重写

## 五、运行方法
运行 main.py：
```bash
python main.py