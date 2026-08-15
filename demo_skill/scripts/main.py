def run_skill(input_data):
    a = input_data.get("a")
    b = input_data.get("b")
    op = input_data.get("op")

    if op not in ["+", "-", "*", "/"]:
        return {"result": None, "msg": "运算符不支持"}

    if op == "+":
        res = a + b
    elif op == "-":
        res = a - b
    elif op == "*":
        res = a * b
    elif op == "/":
        if b == 0:
            return {"result": None, "msg": "除数不能为0"}
        res = a / b
    return {"result": res, "msg": "计算成功"}

# demo测试
if __name__ == "__main__":
    test_input = {"a": 12, "b": 4, "op": "/"}
    print(run_skill(test_input))def run_skill(input_data):
    a = input_data.get("a")
    b = input_data.get("b")
    op = input_data.get("op")

    if op not in ["+", "-", "*", "/"]:
        return {"result": None, "msg": "运算符不支持"}

    if op == "+":
        res = a + b
    elif op == "-":
        res = a - b
    elif op == "*":
        res = a * b
    elif op == "/":
        if b == 0:
            return {"result": None, "msg": "除数不能为0"}
        res = a / b
    return {"result": res, "msg": "计算成功"}

# demo测试
if __name__ == "__main__":
    test_input = {"a": 12, "b": 4, "op": "/"}
    print(run_skill(test_input))
    