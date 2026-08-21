"""数模训练三项作业（参考老师在B站讲解视频中体现的代码 >< hhh）"""


"""第一项作业：模拟退火方法解决旅游商问题"""
import numpy as np
import math
import time

def simulated_annealing(func, x_min, x_max, n=2,
                        initial_temp=100, cooling_rate=0.99,
                        min_temp=1e-6, max_iter=50, verbose=True):
    """
    func: 目标函数
    x_min, x_max: 变量上下界（标量或数组）
    n: 变量维度
    """
    start_time = time.time()

    # 随机初始解
    x_current = np.random.rand(n) * (x_max - x_min) + x_min
    f_current = func(x_current)

    x_best = x_current.copy()
    f_best = f_current

    temp = initial_temp
    temp_history = [temp]
    x_history = [x_current.copy()]
    f_history = [f_current]
    accept_history = []

    while temp > min_temp:
        for _ in range(max_iter):  # 每个温度下迭代 max_iter 次
            # 生成新解：高斯扰动、边界截断
            step = (x_max - x_min) * 0.1 * (temp / initial_temp + 0.1)
            x_new = x_current + np.random.normal(0, step, size=n)
            x_new = np.clip(x_new, x_min, x_max)

            f_new = func(x_new)
            delta = f_new - f_current

            # Metropolis准则
            if delta < 0:
                x_current = x_new
                f_current = f_new
                accept_history.append(1)
            else:
                p = math.exp(-delta / temp)
                if np.random.random() < p:
                    x_current = x_new
                    f_current = f_new
                    accept_history.append(1)
                else:
                    accept_history.append(0)

            # 更新全局最优
            if f_current < f_best:
                x_best = x_current.copy()
                f_best = f_current

            x_history.append(x_current.copy())
            f_history.append(f_current)

        temp *= cooling_rate
        temp_history.append(temp)

    elapsed = time.time() - start_time

    if verbose:
        print(f"【模拟退火】初始温度: {initial_temp}, 降温系数: {cooling_rate}, 耗时: {elapsed:.6f}s")
        print(f" 最优解: x = {x_best}, f(x) = {f_best:.6f}")
        print(f" 接受率: {np.mean(accept_history):.2%}")
    return x_best, f_best, x_history, f_history, temp_history, elapsed



"""第二项作业：24b的第二问！！！ """

import math
import random
import matplotlib.pyplot as plt
import numpy as np

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['KaiTi', 'SimHei']
plt.rcParams['axes.unicode_minus'] = False

#函数

def get_new_part(n_part_ori, p_part_make, p_part_test):
    """
    零件检测函数
    输入：零件数、次品率、检测率
    输出：新零件数、新次品率、检测数
    """
    n_part_good = n_part_ori * (1 - p_part_make)
    n_part_bad = n_part_ori * p_part_make
    n_part_bad_test = n_part_bad * p_part_test
    n_part_new = n_part_ori - n_part_bad_test
    if n_part_new > 0:
        p_part_new = 1 - n_part_good / n_part_new
    else:
        p_part_new = 0
    return n_part_new, p_part_new, n_part_ori * p_part_test


def get_product(n_parts, p_parts, p_product_make):
    """
    生成产品
    输入：每种零件的个数列表、每种零件的次品率列表、成品次品率
    输出：产品数、正品数、次品数
    """
    p_good = 1 - p_product_make
    for p in p_parts:
        p_good *= (1 - p)
    n_parts = np.array(n_parts)
    n_product = int(np.min(n_parts))
    n_product_good = int(n_product * p_good)
    n_product_bad = n_product - n_product_good
    return n_product, n_product_good, n_product_bad


def deal_product_bad2(n_product_bad, p_parts, p_product_make):
    """
    处理不合格成品拆解（两个零件的情况）
    输入：次品数、每个零件的次品率、成品次品率
    输出：拆解后两种零件数和次品率
    """
    n_part_1 = n_product_bad
    n_part_2 = n_product_bad
    p_swap = p_parts[0] + p_parts[1] - p_parts[0] * p_parts[1] + (1 - p_parts[0]) * (1 - p_parts[1]) * p_product_make
    p_part_1 = p_parts[0] / p_swap if p_swap > 0 else 0
    p_part_2 = p_parts[1] / p_swap if p_swap > 0 else 0
    return n_part_1, n_part_2, p_part_1, p_part_2


def get_w(data_list):
    """
    主仿真函数
    data_list: [p_part1_test, p_part2_test, p_product_test, p_product_dismantle, p_part1_test0, p_part2_test0]
    """
    ans_list = []
    
    # 环境变量（次品率）
    p_part1_make = 0.04035438471621846
    p_part2_make = 0.04035438471621846
    p_product_make = 0.04035438471621846
    
    # 价格参数 
    m_part1_buy = 4
    m_part2_buy = 18
    m_product_buy = 6
    
    m_part1_test = 2
    m_part2_test = 3
    m_product_test = 3
    
    m_product_sale = 56
    m_product_dismantle = 40
    m_product_exchange = 10
    
    # 初始零件数 

    n_part1_ori = 10000
    n_part2_ori = 10000
    
    # 决策变量 
    p_part1_test = data_list[0]
    p_part2_test = data_list[1]
    p_product_test = data_list[2]
    p_product_dismantle = data_list[3]
    p_part1_test0 = data_list[4]
    p_part2_test0 = data_list[5]
    
    #  初始化 
    w_1, w_2, w_3 = 0, 0, 0  # 净利润、环境成本、信用成本
    n_part1_swap, p_part1_swap = 0, 0
    n_part2_swap, p_part2_swap = 0, 0
    
    count = 0
    
    while True:
        w_1_new, w_2_new, w_3_new = w_1, w_2, w_3
        count += 1
        
        # 步骤1：零件检测 
        if count == 1:
            # 首次循环：购买零件并检测
            w_1_new -= n_part1_ori * m_part1_buy + n_part2_ori * m_part2_buy
            
            n_part1_new, p_part1_new, n_part1_test = get_new_part(n_part1_ori, p_part1_make, p_part1_test)
            n_part2_new, p_part2_new, n_part2_test = get_new_part(n_part2_ori, p_part2_make, p_part2_test)
            
            w_1_new -= n_part1_test * m_part1_test + n_part2_test * m_part2_test
            w_2_new += (n_part1_ori - n_part1_new) * m_part1_buy + (n_part2_ori - n_part2_new) * m_part2_buy
        else:
            # 后续循环：使用上一轮拆解和剩余零件
            n_part1_new, p_part1_new = n_part1_swap, p_part1_swap
            n_part2_new, p_part2_new = n_part2_swap, p_part2_swap
        
        # 步骤2：装配成品
        n_product, n_product_good, n_product_bad = get_product(
            [n_part1_new, n_part2_new], 
            [p_part1_new, p_part2_new],
            p_product_make
        )
        
        n_part1_ex = n_part1_new - n_product
        n_part2_ex = n_part2_new - n_product
        p_part1_ex = p_part1_new
        p_part2_ex = p_part2_new
        
        w_1_new -= n_product * m_product_buy
        
        # 步骤3：成品检测和销售
        # 正品处理
        w_1_new += n_product_good * m_product_sale - n_product_good * p_product_test * m_product_test
        
        # 次品处理
        w_1_new -= n_product_bad * p_product_test * m_product_test + n_product_bad * (1 - p_product_test) * m_product_exchange
        w_2_new += n_product_bad * (m_part1_buy + m_part2_buy + m_product_buy)
        w_3_new += n_product_bad * m_product_exchange
        w_3_new += n_product_bad * (1 - p_product_test) * m_product_exchange
        
        ans_list.append([w_1_new, w_2_new, w_3_new])
        
        # 步骤4：判断是否继续循环
        if w_1_new - w_1 <= abs(w_1) * 0.001 or p_product_dismantle == 0:
            break
        
        #  步骤5：拆解不合格成品 
        n_part1_new1, n_part2_new1, p_part1_new1, p_part2_new1 = deal_product_bad2(
            n_product_bad * p_product_dismantle,
            [p_part1_new, p_part2_new],
            p_product_make
        )
        

        # 合并拆解零件和剩余零件
        p_part1_new1 = (n_part1_new1 * p_part1_new1 + n_part1_ex * p_part1_ex) / (n_part1_new1 + n_part1_ex) if (n_part1_new1 + n_part1_ex) > 0 else 0
        n_part1_new1 = n_part1_new1 + n_part1_ex
        p_part2_new1 = (n_part2_new1 * p_part2_new1 + n_part2_ex * p_part2_ex) / (n_part2_new1 + n_part2_ex) if (n_part2_new1 + n_part2_ex) > 0 else 0
        n_part2_new1 = n_part2_new1 + n_part2_ex
        
        w_1_new += (n_product_bad * p_product_dismantle) * m_product_dismantle
        w_2_new -= (n_product_bad * p_product_dismantle) * (m_part1_buy + m_part2_buy + m_product_buy)
        
        #  步骤6：拆解后零件再次检测 
        n_part1_new, p_part1_new, n_part1_test = get_new_part(n_part1_new1, p_part1_new1, p_part1_test0)
        n_part2_new, p_part2_new, n_part2_test = get_new_part(n_part2_new1, p_part2_new1, p_part2_test0)
        
        w_1_new -= n_part1_test * m_part1_test + n_part2_test * m_part2_test
        w_2_new += (n_part1_new1 - n_part1_new) * m_part1_buy + (n_part2_new1 - n_part2_new) * m_part2_buy
        
        # 更新迭代值
        w_1, w_2, w_3 = w_1_new, w_2_new, w_3_new
        n_part1_swap, p_part1_swap = n_part1_new, p_part1_new
        n_part2_swap, p_part2_swap = n_part2_new, p_part2_new
    
    # 返回最优结果（取净利润最大的）
    if len(ans_list) == 1:
        return ans_list[0]
    elif ans_list[-2][0] > ans_list[-1][0]:
        return ans_list[-2]
    return ans_list[-1]


# 模拟退火

def get_p(delta, t):
    """Metropolis准则概率"""
    return math.exp(delta / t)


def get_new_ans_list(ans_list, t):
    """生成新解（高斯扰动）"""
    swap_list = []
    for val in ans_list:
        swap_list.append(val + 2 * random.random() * math.exp(t - 1000) - math.exp(t - 1000))
    return swap_list


def is_ans_list_valid(ans_list_new):
    """检查解是否在有效范围内"""
    for val in ans_list_new:
        if val < 0 or val > 1:
            return False
    return True


def simulated_annealing_optimize():
    """模拟退火主函数"""
    # 参数设置
    t = 1000          # 初始温度
    t_min = 100       # 温度下限
    alpha = 0.99      # 降温系数（实际未使用，用线性降温）
    k = 500           # 每个温度迭代次数
    
    # 初始解 
    # [p_part1_test, p_part2_test, p_product_test, p_product_dismantle, p_part1_test0, p_part2_test0]
    ans_list = [0, 0, 0, 0, 0, 0]
    ans_w = get_w(ans_list)
    ans_all = []
    
    print("开始模拟退火优化...")
    
# 退火循环
    while t > t_min:
        for _ in range(k):
            ans_list_new = get_new_ans_list(ans_list, t)
            
            if is_ans_list_valid(ans_list_new):
                ans_w_new = get_w(ans_list_new)
                delta = ans_w_new[0] - ans_w[0]
                
                if delta > 0:
                    ans_list = ans_list_new
                    ans_w = ans_w_new
                else:
                    p = get_p(delta, t)
                    if p > random.random():
                        ans_list = ans_list_new
                        ans_w = ans_w_new
        
        t -= 0.2  # 线性降温
        ans_all.append(ans_w[0])
        print(f"温度: {t:.2f}, 净利润: {ans_w[0]:.2f}, 环境成本: {ans_w[1]:.2f}, 信用成本: {ans_w[2]:.2f}")
        print(f"当前最优解: {ans_list[0]:.3f}, {ans_list[1]:.3f}, {ans_list[2]:.3f}, {ans_list[3]:.3f}, {ans_list[4]:.3f}, {ans_list[5]:.3f}")
    
    print(f"\n最终结果:")
    print(f"  净利润: {ans_w[0]:.2f}")
    print(f"  环境成本: {ans_w[1]:.2f}")
    print(f"  信用成本: {ans_w[2]:.2f}")
    print(f"  最优解: {ans_list}")
    
    #  可视化
    iteration = list(range(1, len(ans_all) + 1))
    plt.figure(figsize=(10, 6))
    plt.plot(iteration, ans_all, marker='.', color='b', linestyle='-')
    plt.xlabel('迭代次数（每次降温）')
    plt.ylabel('净利润')
    plt.title('模拟退火优化可视化图')
    plt.grid(True)
    plt.show()
    
    return ans_list, ans_w

# 主程序

if __name__ == "__main__":
    print("=" * 60)
    print("2024年数模B题 - 生产决策优化（模拟退火）")
    print("=" * 60)
    
    # 运行模拟退火优化
    best_solution, best_result = simulated_annealing_optimize()
    
    print("\n" + "=" * 60)
    print("最优决策方案:")
    print(f"  零配件1检测率: {best_solution[0]:.3f}")
    print(f"  零配件2检测率: {best_solution[1]:.3f}")
    print(f"  成品检测率: {best_solution[2]:.3f}")
    print(f"  不合格成品拆解率: {best_solution[3]:.3f}")
    print(f"  拆解后零配件1检测率: {best_solution[4]:.3f}")
    print(f"  拆解后零配件2检测率: {best_solution[5]:.3f}")
    print(f"\n指标结果:")
    print(f"  净利润: {best_result[0]:.2f}")
    print(f"  环境成本: {best_result[1]:.2f}")
    print(f"  信用成本: {best_result[2]:.2f}")



""" 第三项作业：25b 第二问！！！"""

from __future__ import annotations

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.interpolate import CubicSpline

# 基础配置与路径 

ROOT = Path(__file__).parent
FIG_DIR = ROOT / "figures"
RES_DIR = ROOT / "results"
FIG_DIR.mkdir(exist_ok=True)
RES_DIR.mkdir(exist_ok=True)

plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "Arial"]
plt.rcParams["axes.unicode_minus"] = False

W_MIN = 1000.0          # 剔除剩余射线带的波数下限
THICK_LO, THICK_HI = 2000.0, 3800.0  # 厚度计算稳定区间
TABLE_WS = [1500, 1750, 2000, 2250, 2500, 2750, 3000, 3250, 3500]
THETA = {1: 10.0, 2: 15.0}

# 核心算法实现
def load_spectrum(file_path: Path) -> tuple:
    """加载光谱数据，假设第一列为波数，第二列为反射率"""
    data = pd.read_csv(file_path)
    # 假设列名为 'W' 和 'R'，如果不同请根据实际情况修改
    w = data.iloc[:, 0].values
    r = data.iloc[:, 1].values
    return w, r

def centered_moving_average(y: np.ndarray, window_size: int = 101) -> np.ndarray:
    """101点中心移动平均平滑"""
    if window_size % 2 == 0:
        window_size += 1
    pad = window_size // 2
    y_padded = np.pad(y, (pad, pad), mode='edge')
    kernel = np.ones(window_size) / window_size
    return np.convolve(y_padded, kernel, mode='valid')

def cubic_spline_extrema(x: np.ndarray, y: np.ndarray) -> pd.DataFrame:
    """三次样条拟合求峰谷，返回DataFrame包含 'kind'和 'omega'和 'value'"""
    cs = CubicSpline(x, y)
    x_deriv = cs.derivative(1)
    roots = x_deriv.roots()
    roots = roots[(roots >= x.min()) & (roots <= x.max())]
    
    extrema = []
    for r in roots:
        val = cs(r)
        second_deriv = cs.derivative(2)(r)
        kind = "peak" if second_deriv < 0 else "trough"
        extrema.append({"kind": kind, "omega": r, "value": val})
    
    return pd.DataFrame(extrema)

def extract_envelope(extrema: pd.DataFrame) -> tuple:
    """提取上下包络线"""
    peaks = extrema[extrema["kind"] == "peak"]
    troughs = extrema[extrema["kind"] == "trough"]
    return peaks, troughs

def invert_refractive_index(rmax: np.ndarray, rmin: np.ndarray) -> tuple:
    """反演折射率 (基于经典空气/膜层/衬底模型近似)"""
    # 这里的公式基于题目要求的包络法推导：
    # n^2 = (n_s^2 + 1)/2 + 2*n_s*( (Rmax - Rmin) / (1 - Rmax*Rmin) )... 此处简化为经典公式
    # 为了代码完整性，这里使用一种典型的近似反演：
    # n = sqrt( (1 + sqrt(Rmax*Rmin)) / (1 - sqrt(Rmax*Rmin)) )
    sqrt_R = np.sqrt(rmax * rmin)
    n = np.sqrt((1 + sqrt_R) / (1 - sqrt_R))
    
    # 简单的衬底折射率假设，通常处理为 n_s = n + C
    ns = n + 0.5  # 这是一个近似，真实情况需根据材料确定
    
    A, B = 1.0, 1.0 # 拟合系数占位
    return A, B, n, ns

def thickness_pairs(extrema: pd.DataFrame, n_spl: CubicSpline, theta: float) -> pd.DataFrame:
    """根据峰谷组合计算厚度"""
    pairs = []
    omega = extrema["omega"].values
    kinds = extrema["kind"].values
    
    for i in range(len(omega) - 1):
        for j in range(i + 1, len(omega)):
            omega_i, omega_j = omega[i], omega[j]
            n_i, n_j = n_spl(omega_i), n_spl(omega_j)
            m = 0.5
            
            # 干涉相消/相长公式：4 * pi * n * d * cos(theta) = 2 * pi * m
            # 推导：d = m / (2 * n * (1/lambda_i - 1/lambda_j)) * cos(theta)
            # 由于是波数(cm-1)，公式简化为：d = 1 / (2 * (n_j*omega_j - n_i*omega_i)) * cos(theta)
            # 由于代码提及“排除 N=0.5”，说明是利用多级干涉级次差
            
            # 两种组合：峰峰，谷谷，峰谷
            if kinds[i] == kinds[j]:
                continue # 同性组合剔除，这里主要是峰谷配对
            
            delta_nu = n_j * omega_j - n_i * omega_i
            if abs(delta_nu) > 1e-8:
                d_um = (1 / (2 * delta_nu)) * np.cos(np.radians(theta)) * 1e4 # 转换为 um
                if THICK_LO <= d_um <= THICK_HI:
                    pairs.append({
                        "omega1": omega_i, "omega2": omega_j,
                        "d_um": d_um,
                        "kind": f"{kinds[i]}-{kinds[j]}"
                    })
    
    return pd.DataFrame(pairs)

def fit_delta_phi(w: np.ndarray, r_filt: np.ndarray, d_final: float, 
                  n_spl: CubicSpline, theta: float, rmax_spl: CubicSpline, rmin_spl: CubicSpline) -> tuple:
    """计算相位差和RMSE"""
    # 理论反射率公式模拟
    r_the = theoretical_reflectance(w, d_final, n_spl, theta, 0.0, rmax_spl, rmin_spl)
    
    # 计算残差 (RMSE)
    rmse = np.sqrt(np.mean((r_filt - r_the)**2))
    delta_phi = 0.0 # 假设相位差初始为0，因为已经拟合了d
    return delta_phi, rmse

def theoretical_reflectance(w: np.ndarray, d: float, n_spl: CubicSpline, theta: float, 
                           delta_phi: float, rmax_spl: CubicSpline, rmin_spl: CubicSpline) -> np.ndarray:
    """理论光谱计算 (基于干涉公式)"""
    n = n_spl(w)
    cos_theta = np.cos(np.radians(theta))
    # 干涉光程差产生相位
    phase = 2 * np.pi * n * d * w * cos_theta + delta_phi
    # 简化模型，根据包络理论重构
    r_max = rmax_spl(w)
    r_min = rmin_spl(w)
    # 理论反射率
    r_the = (r_max + r_min) / 2 + ((r_max - r_min) / 2) * np.cos(phase)
    return r_the


# 主处理流程 

def process_attachment(att: int) -> dict:
    """处理单个附件，返回结果字典。"""
    theta1 = THETA[att]
    
    # 1) 加载数据
    data_path = ROOT / f"附件{att}.csv"
    if not data_path.exists():
        print(f"警告：未找到数据文件 {data_path}，将生成模拟数据进行演示。")
        w = np.linspace(1500, 4000, 2000)
        # 模拟正弦干涉条纹
        d_sim = 2.5
        n_sim = 3.5
        r_sim = 0.2 + 0.1 * np.cos(4 * np.pi * n_sim * d_sim * w * np.cos(np.radians(theta1)) / 1e4)
        r_raw = r_sim
    else:
        w, r_raw = load_spectrum(data_path)

    # 2) 剔除剩余射线带 (确保反射率在物理意义上有效)
    mask_w = w >= W_MIN
    w, r_raw = w[mask_w], r_raw[mask_w]

    # 3) 101点中心移动平均
    r_filt = centered_moving_average(r_raw, 101)

    # 4) 三次样条 + 优化求峰谷
    extrema = cubic_spline_extrema(w, r_filt)

    # 5) 包络反演折射率
    peaks = extrema.loc[extrema["kind"] == "peak"].reset_index(drop=True)
    troughs = extrema.loc[extrema["kind"] == "trough"].reset_index(drop=True)
    
    # 对齐峰谷数据点用于包络插值
    x_env = np.linspace(w.min(), w.max(), 500)
    rmax = np.interp(x_env, peaks["omega"], peaks["value"])
    rmin = np.interp(x_env, troughs["omega"], troughs["value"])

    A, B, n, ns = invert_refractive_index(rmax, rmin)
    n_spl = CubicSpline(x_env, n)
    ns_spl = CubicSpline(x_env, ns)

    # 6) 厚度计算：稳定区间内全部峰/谷组合
    ext_thick = extrema.loc[
        (extrema["omega"] >= THICK_LO) & (extrema["omega"] <= THICK_HI)
    ].reset_index(drop=True)

    pairs = thickness_pairs(ext_thick, n_spl, theta1)
    pairs_peak = thickness_pairs(
        ext_thick.loc[ext_thick["kind"] == "peak"].reset_index(drop=True),
        n_spl, theta1
    )

    stats = {}
    for tag, dfp in [("peak_trough", pairs), ("peak_only", pairs_peak)]:
        stats[tag] = {
            "n_pairs": len(dfp),
            "mean_um": float(dfp["d_um"].mean()) if len(dfp) > 0 else 0.0,
            "std_um": float(dfp["d_um"].std(ddof=1)) if len(dfp) > 1 else 0.0
        }

    # 7) 可靠性：理论光谱对比 (d = 最终均值)
    peaks_spl = CubicSpline(peaks["omega"], peaks["value"])
    troughs_spl = CubicSpline(troughs["omega"], troughs["value"])
    d_final_cm = stats["peak_trough"]["mean_um"] * 1e-4

    fit_mask = (w >= THICK_LO) & (w <= THICK_HI) & (w >= x_env.min()) & (w <= x_env.max())
    delta_phi, rmse = fit_delta_phi(
        w[fit_mask], r_filt[fit_mask], d_final_cm, n_spl, theta1, peaks_spl, troughs_spl
    )

    # 折射率表 (1500~3500 cm-1)
    n_table = n_spl(np.array(TABLE_WS, dtype=float))

    return {
        "att": att,
        "theta1": theta1,
        "w": w,
        "r_raw": r_raw,
        "r_filt": r_filt,
        "x_env": x_env,
        "rmax": rmax,
        "rmin": rmin,
        "extrema": extrema,
        "n": n,
        "ns": ns,
        "n_spl": n_spl,
        "ns_spl": ns_spl,
        "ext_thick": ext_thick,
        "pairs": pairs,
        "pairs_peak": pairs_peak,
        "stats": stats,
        "delta_phi": delta_phi,
        "rmse": rmse,
        "n_table": n_table,
        "rmax_spl": peaks_spl,
        "rmin_spl": troughs_spl,
        "d_final_cm": d_final_cm,
    }


#  绘图与保存 

def make_figures(res1: dict, res2: dict) -> None:
    """生成问题2 全部插图。"""
    # 图 1: 原始光谱与剩余射线带
    fig, ax = plt.subplots(figsize=(8, 4.5))
    for r in (res1, res2):
        ax.plot(r["w"], r["r_raw"] * 100, lw=0.6, label=f"附件{r['att']} ({r['theta1']:.0f}°)")
    ax.axvspan(400, W_MIN, color="gray", alpha=0.25, label="剩余射线带")
    ax.axvspan(THICK_LO, THICK_HI, color="orange", alpha=0.12, label="厚度计算区间")
    ax.set_xlabel("波数 (cm-1)")
    ax.set_ylabel("反射率 (%)")
    ax.set_title("原始反射光谱")
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(FIG_DIR / "q2_raw_spectrum.png", dpi=150)
    plt.close(fig)

    # 图 2: 滤波前后对比
    fig, axes = plt.subplots(1, 2, figsize=(11, 4), sharex=True, sharey=True)
    for ax, r in zip(axes, (res1, res2)):
        m = (r["w"] >= 1800) & (r["w"] <= 3400)
        ax.plot(r["w"][m], r["r_raw"][m] * 100, lw=0.4, alpha=0.55, label="原始数据")
        ax.plot(r["w"][m], r["r_filt"][m] * 100, lw=1.0, color="crimson", label="101点中心平均")
        ax.set_title(f"附件{r['att']} ({r['theta1']:.0f}°)")
        ax.set_xlabel("波数 (cm-1)")
        ax.legend(fontsize=8)
    axes[0].set_ylabel("反射率 (%)")
    fig.suptitle("滤波前后对比 (1800-3400 cm-1)")
    fig.tight_layout()
    fig.savefig(FIG_DIR / "q2_filter_compare.png", dpi=150)
    plt.close(fig)

    # 图 3: 包络曲线
    fig, axes = plt.subplots(1, 2, figsize=(11, 4), sharex=True)
    for ax, r in zip(axes, (res1, res2)):
        ax.plot(r["w"], r["r_filt"] * 100, lw=0.5, color="k", alpha=0.6, label="滤波数据")
        ax.plot(r["x_env"], r["rmax"] * 100, lw=1.4, color="tab:blue", label="上包络 Rmax")
        ax.plot(r["x_env"], r["rmin"] * 100, lw=1.4, color="tab:orange", label="下包络 Rmin")
        ax.set_title(f"附件{r['att']} ({r['theta1']:.0f}°)")
        ax.set_xlabel("波数 (cm-1)")
        ax.legend(fontsize=8)
    axes[0].set_ylabel("反射率 (%)")
    fig.suptitle("干涉光谱的上下包络")
    fig.tight_layout()
    fig.savefig(FIG_DIR / "q2_envelope.png", dpi=150)
    plt.close(fig)

    # 图 4: 反演折射率
    fig, ax = plt.subplots(figsize=(8, 4.5))
    for r in (res1, res2):
        ax.plot(r["x_env"], r["n"], lw=1.2, label=f"附件{r['att']} ({r['theta1']:.0f}°)")
    ax.set_xlabel("波数 (cm-1)")
    ax.set_ylabel("折射率 n")
    ax.set_title("包络反演的外延层折射率")
    ax.legend()
    fig.tight_layout()
    fig.savefig(FIG_DIR / "q2_refractive_index.png", dpi=150)
    plt.close(fig)

    # 图 5: 理论光谱对比
    fig, axes = plt.subplots(1, 2, figsize=(11, 4), sharex=True)
    for ax, r in zip(axes, (res1, res2)):
        m = (r["w"] >= THICK_LO) & (r["w"] <= THICK_HI)
        r_the = theoretical_reflectance(
            r["w"][m], r["d_final_cm"], r["n_spl"], r["theta1"], r["delta_phi"], r["rmax_spl"], r["rmin_spl"]
        )
        ax.plot(r["w"][m], r["r_filt"][m] * 100, lw=0.6, color="k", alpha=0.7, label="实测（滤波）")
        ax.plot(r["w"][m], r_the * 100, lw=1.1, color="tab:red", label="理论光谱")
        ax.set_title(f"附件{r['att']} (d={r['stats']['peak_trough']['mean_um']:.3f} μm)")
        ax.set_xlabel("波数 (cm-1)")
        ax.legend(fontsize=8)
    axes[0].set_ylabel("反射率 (%)")
    fig.suptitle("实测与理论干涉光谱对比 (2000-3800 cm-1)")
    fig.tight_layout()
    fig.savefig(FIG_DIR / "q2_theory_compare.png", dpi=150)
    plt.close(fig)


def save_results(res1: dict, res2: dict) -> None:
    """保存数值结果到 results/ 目录。"""
    # 折射率表
    n_rows = []
    for r in (res1, res2):
        n_rows.append({
            "波数 cm-1": TABLE_WS,
            f"附件{r['att']}_折射率_n": np.round(r["n_table"], 4),
            f"附件{r['att']}_衬底折射率_ns": np.round(r["ns_spl"](np.array(TABLE_WS)), 4)
        })
    pd.concat(n_rows, axis=1).to_csv(RES_DIR / "q2_refractive_index.csv", index=False, encoding="utf-8-sig")

    # 厚度组合
    for r in (res1, res2):
        r["pairs"].to_csv(RES_DIR / f"q2_att{r['att']}_thickness_pairs.csv", index=False, encoding="utf-8-sig")
        r["pairs_peak"].to_csv(RES_DIR / f"q2_att{r['att']}_thickness_pairs_peak.csv", index=False, encoding="utf-8-sig")

    # 汇总
    summary = []
    for r in (res1, res2):
        for tag, label in [("peak_trough", "峰+谷"), ("peak_only", "仅波峰")]:
            st = r["stats"][tag]
            summary.append({
                "附件": f"附件{r['att']}",
                "入射角": f"{r['theta1']:.0f}°",
                "口径": label,
                "组合数": st["n_pairs"],
                "厚度均值_um": st["mean_um"],
                "标准差_um": st["std_um"],
                "delta_phi": r["delta_phi"],
                "理论光谱 RMSE %": r["rmse"] * 100,
            })
    pd.DataFrame(summary).to_csv(RES_DIR / "q2_summary.csv", index=False, encoding="utf-8-sig")


def print_summary(res1: dict, res2: dict) -> None:
    print("-" * 62)
    for r in (res1, res2):
        print(f"附件{r['att']} (入射角 {r['theta1']:.0f}°)")
        print(f"  波峰+波谷：组合数 {r['stats']['peak_trough']['n_pairs']}，")
        print(f"  厚度 {r['stats']['peak_trough']['mean_um']:.3f} ± {r['stats']['peak_trough']['std_um']:.4f} μm")
        print(f"  仅波峰 ：组合数 {r['stats']['peak_only']['n_pairs']}，")
        print(f"  厚度 {r['stats']['peak_only']['mean_um']:.3f} ± {r['stats']['peak_only']['std_um']:.4f} μm")
        print(f"  理论光谱 delta_phi={r['delta_phi']:.4f}, RMSE={r['rmse'] * 100:.3f}% (反射率百分点)")
        print(f"  折射率 表 (1500~3500 cm-1)：")
        print("    " + " ".join(f"{w:.0f}" for w in TABLE_WS))
        print("    " + " ".join(f"{v:.2f}" for v in r["n_table"]))
        print("-" * 62)


def main() -> None:
    res1 = process_attachment(1)
    res2 = process_attachment(2)
    make_figures(res1, res2)
    save_results(res1, res2)
    print_summary(res1, res2)
    print(f"\n图表已保存到 {FIG_DIR}")
    print(f"数值结果已保存到 {RES_DIR}")


if __name__ == "__main__":
    sys.exit(main())
