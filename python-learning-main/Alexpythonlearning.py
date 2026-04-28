# -------------------- 1. 导入必须的库 --------------------
# 导入matplotlib的pyplot模块，简写成plt（行业固定写法）
import matplotlib.pyplot as plt
# 导入numpy用来生成简单数据（画图必须用数据）
import numpy as np

# -------------------- 核心概念讲解 --------------------
# Figure = 整张画布（一张纸）
# Axes = 画布上的一个图表区域（真正画图的地方）
# plt.plot() = 画折线图
# plt.scatter() = 画散点图
# plt.bar() = 画柱状图
# plt.pie() = 画饼图

# marker 标记点符号（最常用）：
# 'o' = 圆圈   's' = 方块   '^' = 上三角   'v' = 下三角
# '*' = 星星   '+' = 加号   'x' = 叉号

# 线条样式：
# '-' = 实线   '--' = 虚线   '-.' = 点划线   ':' = 点线

# -------------------- 生成示例数据 --------------------
# 生成0到10之间，共20个均匀数字
x = np.linspace(0, 10, 20)
# 生成正弦曲线数据
y1 = np.sin(x)
# 生成余弦曲线数据
y2 = np.cos(x)
# 生成随机整数数据（用于柱状图）
y_bar = [3, 6, 2, 7, 5]
# 分类名称
categories = ['A', 'B', 'C', 'D', 'E']

# -------------------- 1. 画第一个图：折线图（带标记、颜色、线条） --------------------
# 创建画布大小：宽10英寸，高6英寸
plt.figure(figsize=(10, 6))

# 画第一条线：红色、虚线、圆圈标记、线宽2
plt.plot(x, y1, color='red', linestyle='--', marker='o', 
         linewidth=2, markersize=8, label='sin(x)')

# 画第二条线：蓝色、实线、方形标记、线宽2
plt.plot(x, y2, color='blue', linestyle='-', marker='s', 
         linewidth=2, markersize=8, label='cos(x)')

# 添加X轴名称
plt.xlabel('X 轴', fontsize=12)
# 添加Y轴名称
plt.ylabel('Y 轴', fontsize=12)
# 添加图表大标题
plt.title('Matplotlib 折线图（带符号+样式）', fontsize=15)
# 显示图例（就是label对应的说明）
plt.legend()
# 显示网格线（方便看数值）
plt.grid(True)
# 显示图表
plt.show()

# -------------------- 2. 画第二个图：散点图（不同符号对比） --------------------
plt.figure(figsize=(8, 5))

# 圆圈标记
plt.scatter(x, y1, marker='o', color='purple', s=100, label='圆圈 o')
# 三角标记
plt.scatter(x, y2, marker='^', color='green', s=100, label='三角 ^')
# 星星标记
plt.scatter(x, y1+y2, marker='*', color='orange', s=150, label='星星 *')

plt.xlabel('X')
plt.ylabel('Y')
plt.title('散点图 - 各种 marker 符号对比')
plt.legend()
plt.grid()
plt.show()

# -------------------- 3. 画第三个图：柱状图 --------------------
plt.figure(figsize=(7, 5))

# 画柱状图：蓝色、透明度0.7
plt.bar(categories, y_bar, color='skyblue', alpha=0.7)

# 在柱子顶部显示数值
for i, v in enumerate(y_bar):
    plt.text(i, v + 0.1, str(v), ha='center')

plt.xlabel('分类')
plt.ylabel('数值')
plt.title('柱状图示例')
plt.show()

# -------------------- 4. 画第四个图：饼图 --------------------
plt.figure(figsize=(6,6))

sizes = [25, 30, 20, 25]
labels = ['苹果','香蕉','橙子','葡萄']
colors = ['red','yellow','orange','purple']

# 画饼图
plt.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%', 
        shadow=True, explode=(0,0.1,0,0))

# 保证饼图是正圆形
plt.axis('equal')
plt.title('饼图示例')
plt.show()