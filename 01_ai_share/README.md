# CCNU Summer Python - AI Share 演示项目 🚀

本目录为 **华中师范大学 Python 暑期课程 - AI 人工智能分享模块** 的交互式 Demo 项目。项目包含 **Web 网页端交互应用** (`app.py`) 以及 **终端 CLI 演示脚本** (`cli_demo.py`)。

---

## 🌟 项目功能亮点

本项目包含四大 AI 核心领域的互动探究与可视化展示：

1. 💬 **智能文本分析与语义挖掘** (NLP & Sentiment Analysis)
   - 文本词频统计与柱状图可视化
   - 语义情绪极性分析 (正向 / 中性 / 消极)
2. 📊 **机器学习互动与决策边界** (Machine Learning & Decision Boundary)
   - 合成数据集选择：双月形 (Moons)、同心圆 (Circles)、高斯簇 (Blobs)、线性可分 (Linear)
   - 交互式算法拟合：支持向量机 (SVM)、随机森林 (Random Forest)、K 近邻 (KNN)、逻辑回归
   - 2D 空间决策划分边界与模型准确率/F1分数实时计算
3. 🖼️ **计算机视觉与图像特效处理** (Computer Vision & Image Filters)
   - 支持自定义图片上传或系统高能测试图形生成
   - 经典图像滤波：高斯平滑、Canny 边缘提取、灰度变换、轮廓增强
   - 亮度/对比度调节与 RGB 色彩通道直方图统计
4. 🧠 **神经网络前向传播与激活函数** (Neural Networks & Activation Explorer)
   - 激活函数探究：ReLU, Sigmoid, Tanh, LeakyReLU, GELU 及其一阶导数（梯度）曲线绘制
   - 单神经元前向计算器：调节输入特征 \(x_1, x_2\)、权重 \(w_1, w_2\) 与偏置 \(b\)，实时推导激活输出 \(a = \sigma(z)\)

---

## 🛠️ 快速运行指南

### 1. 安装依赖包

确保 Python 3.9+ 环境已就绪，在 `01_ai_share` 目录运行：

```bash
pip install -r requirements.txt
```

### 2. 运行 Web 交互应用 (推荐 🌐)

在终端运行以下命令，系统会自动在浏览器打开交互式应用界面：

```bash
streamlit run app.py
```

### 3. 运行终端 CLI 动画演示 (🖥️)

如果希望在命令行终端体验 AI 模型训练过程模拟、性能 Benchmark 比对表与管道拓扑图：

```bash
python cli_demo.py
```

---

## 📂 目录文件说明

- `app.py`: Streamlit 主程序，包含 4 大 AI 核心交互模块与现代化暗色调 UI
- `cli_demo.py`: 基于 `rich` 库构建的终端美化演示程序
- `requirements.txt`: 项目所依赖的 Python 库清单
- `README.md`: 项目使用说明文档

---

*CCNU Summer Python Course - AI Share Module © 2026*
