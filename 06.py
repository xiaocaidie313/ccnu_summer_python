import numpy as np
import pandas as pd
from scipy.signal import find_peaks, savgol_filter

def calc_thickness(filepath, theta1_deg, n_const=2.56):
    df = pd.read_excel(filepath)
    sigma = df.iloc[:, 0].values
    R_raw = df.iloc[:, 1].values

    # 平滑降噪
    R_smooth = savgol_filter(R_raw, window_length=21, polyorder=3)
    # 查找反射率峰值
    peaks_idx, _ = find_peaks(R_smooth, distance=12)
    sigma_peaks = np.sort(sigma[peaks_idx])

    theta1 = np.radians(theta1_deg)
    sin_theta1 = np.sin(theta1)
    cos_theta2 = np.sqrt(1 - sin_theta1 ** 2 / (n_const ** 2))

    delta_sigma = np.diff(sigma_peaks)
    delta_mean = np.mean(delta_sigma)
    d_cm = 1 / (2 * n_const * cos_theta2 * delta_mean)
    d_um = d_cm * 10000
    return round(d_um, 2)

# 分别计算两组数据
d1 = calc_thickness("附件1.xlsx", 10)
d2 = calc_thickness("附件2.xlsx", 15)

print(f"附件1(入射角10°) 外延层厚度：{d1} μm")
print(f"附件2(入射角15°) 外延层厚度：{d2} μm")
print(f"两组数据平均厚度：{round((d1+d2)/2,2)} μm")