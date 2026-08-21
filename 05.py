import itertools

# 6组情景：p1,c1_buy,c1_t,p2,c2_buy,c2_t,p_fin,c_assemble,c_fin_t,price,swap_loss,dis_cost
cases = [
    [0.10, 4, 2, 0.10, 18, 3, 0.10, 6, 3, 56, 6, 5],   # 情景1
    [0.20, 4, 2, 0.20, 18, 3, 0.20, 6, 3, 56, 6, 5],   # 情景2
    [0.10, 4, 2, 0.10, 18, 3, 0.10, 6, 3, 56, 30, 5],  # 情景3
    [0.20, 4, 1, 0.20, 18, 1, 0.20, 6, 2, 56, 30, 5],  # 情景4
    [0.10, 4, 8, 0.20, 18, 1, 0.10, 6, 2, 56, 10, 5],  # 情景5
    [0.05, 4, 2, 0.05, 18, 3, 0.05, 6, 3, 56, 10, 40]  # 情景6
]

# 修正：形参刚好16个，匹配数据+4个决策变量
def calc_expected_cost(p1, c1_buy, c1_t, p2, c2_buy, c2_t, p_fin, c_assemble, c_fin_t, price, swap_loss, dis_cost, x1, x2, y, z):
    def part_cost(p, buy, tcost, do_test):
        if do_test == 1:
            return buy / (1 - p) + tcost
        else:
            return buy

    pc1 = part_cost(p1, c1_buy, c1_t, x1)
    pc2 = part_cost(p2, c2_buy, c2_t, x2)
    base = pc1 + pc2

    if z == 1:
        if y == 1:
            per_loop = base + c_assemble + c_fin_t + dis_cost
            bad = p_fin
            E_total = per_loop / (1 - bad)
        else:
            per_loop = base + c_assemble + swap_loss + dis_cost
            bad = p_fin
            E_total = per_loop / (1 - bad)
    else:
        good_prob = 1 - p_fin
        if y == 1:
            E_total = (base + c_assemble + c_fin_t) / good_prob
        else:
            E_total = (base + c_assemble + swap_loss) / good_prob
    return E_total


for idx, para in enumerate(cases, 1):
    best_cost = float("inf")
    best_decision = None
    # 遍历全部16种决策组合
    for x1, x2, y, z in itertools.product([0, 1], [0, 1], [0, 1], [0, 1]):
        # para共12个数据 + x1,x2,y,z 4个变量 = 16个参数，完美匹配函数
        ec = calc_expected_cost(*para, x1, x2, y, z)
        if ec < best_cost:
            best_cost = ec
            best_decision = (x1, x2, y, z)
    print(f"====情景{idx}====")
    print(f"最优决策：x1(零件1检测),x2(零件2检测),y(成品检测),z(拆解) = {best_decision}")
    print(f"单位成品最小期望成本：{best_cost:.2f}")
    print("说明：1=检测/拆解，0=不检测/不拆解\n")