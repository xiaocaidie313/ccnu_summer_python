def cal_average(lst):
    if len(lst)==0:
        return 0
    return sum(lst)/len(lst)

data=[10,20,30,40]
res=cal_average(data)
print(res)