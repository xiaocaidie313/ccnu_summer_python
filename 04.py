import math
import random

class SimulatedAnnealingTSP:
    def __init__(self, city_num, cities, T=100, T_min=1e-4, alpha=0.95, iter_per_temp=200):
        self.city_num = city_num
        self.cities = cities
        self.T = T
        self.T_min = T_min
        self.alpha = alpha
        self.iter_per_temp = iter_per_temp
        # 初始化随机路径
        self.best_path = list(range(city_num))
        random.shuffle(self.best_path)
        self.best_dist = self.calc_total_dist(self.best_path)

    def distance(self, i, j):
        """计算两个城市欧氏距离"""
        x1, y1 = self.cities[i]
        x2, y2 = self.cities[j]
        return math.hypot(x1 - x2, y1 - y2)

    def calc_total_dist(self, path):
        """计算TSP回路总距离，最后回到起点"""
        total = 0.0
        n = len(path)
        for k in range(n):
            u = path[k]
            v = path[(k + 1) % n]
            total += self.distance(u, v)
        return total

    def generate_new_solution(self, path):
        """2‑opt邻域扰动，反转片段生成新路径"""
        new_path = path.copy()
        i, j = sorted(random.sample(range(self.city_num), 2))
        new_path[i:j+1] = reversed(new_path[i:j+1])
        return new_path

    def metropolis(self, delta, T):
        """Metropolis接受准则"""
        if delta < 0:
            return True
        p = math.exp(-delta / T)
        return random.random() < p

    def run(self):
        current_path = self.best_path.copy()
        current_dist = self.best_dist

        while self.T > self.T_min:
            for _ in range(self.iter_per_temp):
                new_path = self.generate_new_solution(current_path)
                new_dist = self.calc_total_dist(new_path)
                delta = new_dist - current_dist

                if self.metropolis(delta, self.T):
                    current_path = new_path
                    current_dist = new_dist
                    if current_dist < self.best_dist:
                        self.best_path = current_path.copy()
                        self.best_dist = current_dist
            # 降温
            self.T *= self.alpha
        return self.best_path, self.best_dist


if __name__ == "__main__":
    random.seed(42)
    city_count = 8
    # 随机生成城市坐标
    city_coords = [(random.uniform(0, 100), random.uniform(0, 100)) for _ in range(city_count)]

    sa_solver = SimulatedAnnealingTSP(city_num=city_count, cities=city_coords)
    best_route, best_length = sa_solver.run()

    print("城市坐标列表：", city_coords)
    print("最优路径(城市编号)：", best_route)
    print(f"回路总距离：{best_length:.2f}")