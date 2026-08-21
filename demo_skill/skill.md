# my_demo_skill
## 能力简介
一个简易四则计算Skill，接收两个数字与运算符，返回运算结果。
只支持 + - * /，除数为0时返回错误提示。

## 输入格式
json:
{
  "a": float,
  "b": float,
  "op": str
}

## 输出格式
json:
{
  "result": float | null,
  "msg": str
}

## 约束规则
1. op只能是 "+" "-" "*" "/"
2. 除法时 b 不能等于 0
3. 不做高精度大数运算