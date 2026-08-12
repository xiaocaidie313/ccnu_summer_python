import streamlit as st
import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as gg
from plotly.subplots import make_subplots
import matplotlib.pyplot as plt
from PIL import Image, ImageFilter, ImageEnhance, ImageOps
from sklearn.datasets import make_moons, make_circles, make_classification, make_blobs
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score
import io
import time

# ==========================================
# 页面配置与 CSS 样式注入
# ==========================================
st.set_page_config(
    page_title="CCNU Summer Python - AI Share Demo",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 注入自定义 CSS
st.markdown("""
<style>
    /* 全局风格提升 */
    .main {
        background-color: #0f172a;
        color: #f8fafc;
    }
    
    /* 卡片式容器 */
    .metric-card {
        background: linear-gradient(135deg, rgba(30, 41, 59, 0.8), rgba(15, 23, 42, 0.9));
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 12px;
        padding: 20px;
        margin-bottom: 15px;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
    }
    
    /* 渐变标题 */
    .gradient-header {
        font-size: 2.2rem;
        font-weight: 800;
        background: linear-gradient(90deg, #38bdf8, #818cf8, #c084fc);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.5rem;
    }
    
    .sub-header {
        font-size: 1.1rem;
        color: #94a3b8;
        margin-bottom: 1.5rem;
    }

    /* 状态标签 */
    .badge {
        background-color: #3b82f6;
        color: white;
        padding: 4px 10px;
        border-radius: 9999px;
        font-size: 0.8rem;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

# ==========================================
# 侧边栏导航
# ==========================================
st.sidebar.image("https://img.icons8.com/isometric/100/brain.png", width=70)
st.sidebar.title("CCNU AI Share 💡")
st.sidebar.caption("华中师范大学 Python 暑期 AI 交互实验室")

menu = st.sidebar.radio(
    "选择体验模块:",
    [
        "🏠 实验室首页",
        "💬 智能文本分析与语义挖掘",
        "📊 机器学习互动与决策边界",
        "🖼️ 计算机视觉与图像特效处理",
        "🧠 神经网络前向传播与激活函数"
    ]
)

st.sidebar.markdown("---")
st.sidebar.info("💡 **提示**: 本 Demo 采用 Python, Streamlit, Scikit-Learn, Plotly 与 PIL 共同构建。")

# ==========================================
# 模块 0: 实验室首页
# ==========================================
if menu == "🏠 实验室首页":
    st.markdown('<div class="gradient-header">Welcome to CCNU AI Share Lab 🤖</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">华中师范大学 Python 暑期课程 - 人工智能应用与交互展示</div>', unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown("""
        <div class="metric-card">
            <h3>💬 文本分析</h3>
            <p style="color:#94a3b8;">语义情感判断、词频提取与多维度文本度量</p>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class="metric-card">
            <h3>📊 机器学习</h3>
            <p style="color:#94a3b8;">多模型对比、动态超参数调节与决策边界可视化</p>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class="metric-card">
            <h3>🖼️ 计算机视觉</h3>
            <p style="color:#94a3b8;">图像滤波、边缘检测、色彩通道分析与卷积操作</p>
        </div>
        """, unsafe_allow_html=True)
    with col4:
        st.markdown("""
        <div class="metric-card">
            <h3>🧠 神经网络</h3>
            <p style="color:#94a3b8;">激活函数图形探究与单层神经元前向计算演练</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("### 🌟 快速体验指引")
    st.write("""
    请通过左侧边栏切换不同的 AI 演示模块：
    1. **文本分析**: 尝试输入一段中文/英文文本，实时计算文本情绪倾向与词频分布。
    2. **机器学习**: 选择月牙形 (Moons)、同心圆 (Circles) 等经典数据集，观察 SVM、随机森林、KNN 的拟合效果。
    3. **计算机视觉**: 上传个人图片或生成测试图像，实时体验高斯模糊、Canny边缘检测、直方图均衡化。
    4. **神经网络**: 交互式观察 ReLU, Sigmoid, Tanh, GELU 及其导数曲线，体验参数权重如何改变神经元输出。
    """)

# ==========================================
# 模块 1: 智能文本分析
# ==========================================
elif menu == "💬 智能文本分析与语义挖掘":
    st.markdown('<div class="gradient-header">💬 智能文本分析与语义挖掘</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">对输入的文本进行情绪倾向评估、字符特征计算与词频可视化</div>', unsafe_allow_html=True)

    preset_texts = {
        "自定义文本": "",
        "正面积极评价": "CCNU的Python暑期课程太棒了！老师讲解非常生动丰富，代码实践收益匪浅，AI技术的分享开阔了我们的视野！",
        "负面反馈样例": "今天的算法演示稍显复杂，代码运行有一些错误提示，希望能提供更多的步骤拆解和注释说明。",
        "学术技术摘要": "Artificial intelligence and deep learning models have revolutionized modern natural language processing. Machine learning techniques allow rapid extraction of semantics and automated reasoning."
    }

    selected_preset = st.selectbox("预设文本样例选择:", list(preset_texts.keys()))
    initial_text = preset_texts[selected_preset] if selected_preset != "自定义文本" else "Python与人工智能结合开启了无限可能性！"

    user_input = st.text_area("输入分析文本:", value=initial_text, height=120)

    if st.button("🚀 开始智能分析", type="primary"):
        with st.spinner("正在提取语义特征并分析..."):
            time.sleep(0.3) # 模拟计算延迟
            
            # 计算规则基础的情感得分（示例）
            pos_words = ["棒", "好", "精彩", "生动", "收益匪浅", "开阔", "喜欢", "革命性", "revolutionized", "rapid", "great", "excellent"]
            neg_words = ["复杂", "错误", "难", "失望", "差", "糟糕", "麻烦", "slow", "error", "bad"]
            
            words = user_input.replace("\n", " ").split(" ")
            char_count = len(user_input)
            word_count = len([w for w in user_input if w.strip()])
            
            score = 50.0
            for w in pos_words:
                if w in user_input:
                    score += 15.0
            for w in neg_words:
                if w in user_input:
                    score -= 15.0
            score = min(max(score, 0.0), 100.0)

            # 布局展示
            c1, c2, c3 = st.columns(3)
            c1.metric("总字符数", f"{char_count} 个")
            c2.metric("有效词汇/汉字数", f"{word_count} 个")
            
            sentiment_label = "😊 积极向上" if score > 60 else ("😐 中性平和" if score >= 40 else "🙁 消极偏保守")
            c3.metric("语义情绪评估", sentiment_label, delta=f"{score - 50:.1f} 分")

            # 简单的分词词频统计
            freq_dict = {}
            cleaned_str = "".join([ch for ch in user_input if ch.isalnum() or ch in [" ", "\n"]])
            tokens = cleaned_str.lower().split() if any(ord(c) < 128 for c in cleaned_str) else list(cleaned_str)
            for t in tokens:
                if len(t.strip()) > 0 and t not in ["的", "了", "在", "是", "和", "与", "and", "the", "to", "of", "in"]:
                    freq_dict[t] = freq_dict.get(t, 0) + 1
            
            df_freq = pd.DataFrame(list(freq_dict.items()), columns=["词汇/字", "出现频率"]).sort_values(by="出现频率", ascending=False).head(10)

            st.markdown("#### 📊 词频分布分析 (Top 10)")
            fig = px.bar(
                df_freq, 
                x="词汇/字", 
                y="出现频率", 
                color="出现频率", 
                color_continuous_scale="Viridis",
                title="文本高频特征项"
            )
            fig.update_layout(template="plotly_dark", height=380)
            st.plotly_chart(fig, use_container_width=True)

# ==========================================
# 模块 2: 机器学习分类与决策边界
# ==========================================
elif menu == "📊 机器学习互动与决策边界":
    st.markdown('<div class="gradient-header">📊 机器学习分类与决策边界</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">在线选择分类算法与数据集，实时观察不同模型的空间决策划分特征</div>', unsafe_allow_html=True)

    col_ctrl, col_viz = st.columns([1, 2.5])

    with col_ctrl:
        st.markdown("#### ⚙️ 模型与数据配置")
        dataset_type = st.selectbox("1. 选取合成数据集:", ["双月形 (Moons)", "同心圆 (Circles)", "高斯簇 (Blobs)", "线性可分 (Linear)"])
        noise = st.slider("数据噪声 / 散布度:", 0.0, 0.5, 0.2, 0.05)
        n_samples = st.slider("样本数量:", 100, 500, 250, 50)
        
        model_type = st.selectbox("2. 选择分类模型算法:", ["随机森林 (Random Forest)", "支持向量机 (SVM RBF)", "K近邻算法 (KNN)", "逻辑回归 (Logistic Regression)"])

        # 超参数
        if "Random Forest" in model_type:
            n_estimators = st.slider("树的数量 (n_estimators):", 5, 100, 20)
            max_depth = st.slider("最大深度 (max_depth):", 1, 15, 5)
            clf = RandomForestClassifier(n_estimators=n_estimators, max_depth=max_depth, random_state=42)
        elif "SVM" in model_type:
            C = st.slider("惩罚系数 C:", 0.1, 10.0, 1.0, 0.5)
            clf = SVC(C=C, kernel="rbf", probability=True, random_state=42)
        elif "KNN" in model_type:
            n_neighbors = st.slider("邻居节点数 K:", 1, 15, 5)
            clf = KNeighborsClassifier(n_neighbors=n_neighbors)
        else:
            clf = LogisticRegression()

    with col_viz:
        # 生成数据
        if dataset_type == "双月形 (Moons)":
            X, y = make_moons(n_samples=n_samples, noise=noise, random_state=42)
        elif dataset_type == "同心圆 (Circles)":
            X, y = make_circles(n_samples=n_samples, noise=noise, factor=0.5, random_state=42)
        elif dataset_type == "高斯簇 (Blobs)":
            X, y = make_blobs(n_samples=n_samples, centers=2, cluster_std=1.0 + noise*3, random_state=42)
        else:
            X, y = make_classification(n_samples=n_samples, n_features=2, n_redundant=0, n_informative=2, random_state=42, n_clusters_per_class=1)

        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)
        clf.fit(X_train, y_train)

        y_pred = clf.predict(X_test)
        acc = accuracy_score(y_test, y_pred)
        f1 = f1_score(y_test, y_pred)

        # 绘制决策边界 Meshgrid
        x_min, x_max = X[:, 0].min() - 0.5, X[:, 0].max() + 0.5
        y_min, y_max = X[:, 1].min() - 0.5, X[:, 1].max() + 0.5
        xx, yy = np.meshgrid(np.linspace(x_min, x_max, 100), np.linspace(y_min, y_max, 100))
        Z = clf.predict(np.c_[xx.ravel(), yy.ravel()])
        Z = Z.reshape(xx.shape)

        fig = gg.Figure()
        # 背景决策区域
        fig.add_trace(gg.Contour(
            x=np.linspace(x_min, x_max, 100),
            y=np.linspace(y_min, y_max, 100),
            z=Z,
            showscale=False,
            colorscale=[[0, 'rgba(59, 130, 246, 0.3)'], [1, 'rgba(239, 68, 68, 0.3)']],
            line=dict(width=0)
        ))
        # 散点
        fig.add_trace(gg.Scatter(
            x=X_test[y_test==0, 0], y=X_test[y_test==0, 1],
            mode='markers', name='类别 0 (测试集)',
            marker=dict(size=8, color='#3b82f6', symbol='circle', line=dict(width=1, color='white'))
        ))
        fig.add_trace(gg.Scatter(
            x=X_test[y_test==1, 0], y=X_test[y_test==1, 1],
            mode='markers', name='类别 1 (测试集)',
            marker=dict(size=8, color='#ef4444', symbol='x', line=dict(width=1, color='white'))
        ))

        fig.update_layout(
            title=f"模型: {model_type} | 测试集准确率 (Accuracy): {acc:.2f} | F1 Score: {f1:.2f}",
            template="plotly_dark",
            xaxis_title="特征 X1",
            yaxis_title="特征 X2",
            height=500
        )
        st.plotly_chart(fig, use_container_width=True)

# ==========================================
# 模块 3: 计算机视觉与图像特效
# ==========================================
elif menu == "🖼️ 计算机视觉与图像特效处理":
    st.markdown('<div class="gradient-header">🖼️ 计算机视觉与图像特效处理</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">在线加载图像并实时应用高斯平滑、边缘提取、灰度变换与颜色通道分析</div>', unsafe_allow_html=True)

    # 产生合成示例图像
    def create_synthetic_image():
        img_arr = np.zeros((300, 400, 3), dtype=np.uint8)
        # 画一些几何图形
        for i in range(300):
            for j in range(400):
                img_arr[i, j, 0] = (i + j) % 256  # Red channel
                img_arr[i, j, 1] = (i * 2) % 256  # Green channel
                img_arr[i, j, 2] = (j * 2) % 256  # Blue channel
        img = Image.fromarray(img_arr)
        return img

    uploaded_file = st.file_uploader("上传自定义图片 (支持 JPG, PNG):", type=["jpg", "jpeg", "png"])
    
    if uploaded_file is not None:
        raw_image = Image.open(uploaded_file).convert("RGB")
    else:
        st.info("💡 当前未上传图片，系统已自动生成动态色彩测试图形。")
        raw_image = create_synthetic_image()

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("#### 📷 原始图像")
        st.image(raw_image, use_container_width=True)

    # 图像处理参数控制
    st.markdown("#### 🛠️ 图像变换处理面板")
    filter_option = st.selectbox("选择滤镜算法:", ["原图", "灰度图 (Grayscale)", "高斯模糊 (Gaussian Blur)", "边缘检测 (Find Edges)", "轮廓增强 (Contour)"])
    brightness = st.slider("亮度调节:", 0.2, 2.0, 1.0, 0.1)
    contrast = st.slider("对比度调节:", 0.2, 2.0, 1.0, 0.1)

    # 执行图像处理
    processed_image = raw_image.copy()

    # 滤镜应用
    if filter_option == "灰度图 (Grayscale)":
        processed_image = ImageOps.grayscale(processed_image).convert("RGB")
    elif filter_option == "高斯模糊 (Gaussian Blur)":
        processed_image = processed_image.filter(ImageFilter.GaussianBlur(radius=3))
    elif filter_option == "边缘检测 (Find Edges)":
        processed_image = processed_image.filter(ImageFilter.FIND_EDGES)
    elif filter_option == "轮廓增强 (Contour)":
        processed_image = processed_image.filter(ImageFilter.CONTOUR)

    # 增强调整
    enhancer_b = ImageEnhance.Brightness(processed_image)
    processed_image = enhancer_b.enhance(brightness)
    enhancer_c = ImageEnhance.Contrast(processed_image)
    processed_image = enhancer_c.enhance(contrast)

    with c2:
        st.markdown("#### 🎨 处理结果")
        st.image(processed_image, use_container_width=True)

    # RGB 通道直方图分析
    st.markdown("#### 📈 图像 RGB 通道色彩直方图分析")
    img_np = np.array(processed_image)
    
    fig_hist = gg.Figure()
    colors = ['red', 'green', 'blue']
    for idx, col in enumerate(colors):
        counts, bins = np.histogram(img_np[:, :, idx], bins=32, range=(0, 256))
        fig_hist.add_trace(gg.Scatter(
            x=bins[:-1], y=counts, name=f'{col.upper()} 通道',
            line=dict(color=col, width=2)
        ))
    
    fig_hist.update_layout(
        template="plotly_dark",
        xaxis_title="像素亮度 (0 - 255)",
        yaxis_title="像素频数",
        height=320,
        margin=dict(l=20, r=20, t=30, b=20)
    )
    st.plotly_chart(fig_hist, use_container_width=True)

# ==========================================
# 模块 4: 神经网络与激活函数
# ==========================================
elif menu == "🧠 神经网络前向传播与激活函数":
    st.markdown('<div class="gradient-header">🧠 神经网络前向传播与激活函数探索</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">探索深度学习核心要素：常见激活函数的非线性映射与其一阶导数（梯度）特性</div>', unsafe_allow_html=True)

    col_act, col_neuron = st.columns([1.2, 1])

    with col_act:
        st.markdown("#### 📉 激活函数与梯度曲线")
        act_name = st.selectbox("选择激活函数:", ["ReLU", "Sigmoid", "Tanh", "LeakyReLU", "GELU"])
        
        x = np.linspace(-5.0, 5.0, 300)

        if act_name == "ReLU":
            y = np.maximum(0, x)
            dy = np.where(x > 0, 1.0, 0.0)
        elif act_name == "Sigmoid":
            y = 1.0 / (1.0 + np.exp(-x))
            dy = y * (1.0 - y)
        elif act_name == "Tanh":
            y = np.tanh(x)
            dy = 1.0 - y**2
        elif act_name == "LeakyReLU":
            alpha = 0.1
            y = np.where(x > 0, x, alpha * x)
            dy = np.where(x > 0, 1.0, alpha)
        else: # GELU 纯近似公式
            y = 0.5 * x * (1 + np.tanh(np.sqrt(2 / np.pi) * (x + 0.044715 * x**3)))
            dy = np.gradient(y, x)

        fig_act = make_subplots(rows=2, cols=1, shared_xaxes=True, subplot_titles=(f"函数值 f(x) - {act_name}", f"一阶导数 f'(x) (梯度)"))
        fig_act.add_trace(gg.Scatter(x=x, y=y, name="f(x)", line=dict(color="#38bdf8", width=3)), row=1, col=1)
        fig_act.add_trace(gg.Scatter(x=x, y=dy, name="f'(x)", line=dict(color="#f43f5e", width=2, dash="dash")), row=2, col=1)

        fig_act.update_layout(template="plotly_dark", height=450, showlegend=True)
        st.plotly_chart(fig_act, use_container_width=True)

    with col_neuron:
        st.markdown("#### ⚡ 交互式神经元计算器 (Single Neuron)")
        st.write("公式: $z = w_1 x_1 + w_2 x_2 + b$, 输出 $a = \\sigma(z)$")
        
        x1 = st.slider("输入 x1:", -2.0, 2.0, 1.0, 0.1)
        x2 = st.slider("输入 x2:", -2.0, 2.0, -0.5, 0.1)
        w1 = st.slider("权重 w1:", -3.0, 3.0, 0.8, 0.1)
        w2 = st.slider("权重 w2:", -3.0, 3.0, -1.2, 0.1)
        b = st.slider("偏置 b:", -2.0, 2.0, 0.2, 0.1)

        z = w1 * x1 + w2 * x2 + b
        
        # 计算当前所选激活函数下的输出
        if act_name == "ReLU":
            a = max(0.0, z)
        elif act_name == "Sigmoid":
            a = 1.0 / (1.0 + np.exp(-z))
        elif act_name == "Tanh":
            a = np.tanh(z)
        elif act_name == "LeakyReLU":
            a = z if z > 0 else 0.1 * z
        else:
            a = 0.5 * z * (1 + np.tanh(np.sqrt(2 / np.pi) * (z + 0.044715 * z**3)))

        st.markdown(f"""
        <div class="metric-card">
            <h4>计算推导流程:</h4>
            <p>1. 加权和 <b>z</b> = ({w1:.2f} × {x1:.2f}) + ({w2:.2f} × {x2:.2f}) + {b:.2f} = <span style="color:#38bdf8;font-size:1.2rem;font-weight:bold;">{z:.4f}</span></p>
            <p>2. 应用激活函数 <b>{act_name}(z)</b></p>
            <p>3. 神经元最终激活输出 <b>a</b> = <span style="color:#4ade80;font-size:1.4rem;font-weight:bold;">{a:.4f}</span></p>
        </div>
        """, unsafe_allow_html=True)

# 页脚
st.markdown("---")
st.caption("CCNU Summer Python Course - AI Share Module Demo © 2026")
