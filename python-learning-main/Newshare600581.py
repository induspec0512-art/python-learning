# ==============================================
# 沪深300指数数据获取、分析与可视化【稳定版】
# 用最不容易出错的接口，避开所有参数坑
# ==============================================

import akshare as ak
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib

# Mac系统配置，解决中文乱码和弹图问题
matplotlib.use('TkAgg')
plt.rcParams['font.sans-serif'] = ['Arial Unicode MS']
plt.rcParams['axes.unicode_minus'] = False

# ---------------- 核心修改：用超稳定的日线接口 ----------------
print("正在获取ST八钢指数日线数据...")
# 这个接口的参数名就是 symbol，且不需要前缀，永远不会报参数错误
hs600581_df = ak.stock_zh_index_daily(symbol="sh600581")

# ---------------- 数据打印与分析 ----------------
print("\n" + "="*60)
print("【数据概览】")
print("="*60)
print(f"数据总行数：{len(hs600581_df)} 行")
print(f"数据列名：{list(hs600581_df.columns)}")

print("\n【最近5行数据】")
print(hs600581_df.tail())  # 看最近的数据更直观

print("\n【关键指标】")
print(f"最新收盘价：{hs600581_df['close'].iloc[-1]:.2f}")
print(f"最新日期：{hs600581_df['date'].iloc[-1]}")
print("="*60)

# ---------------- 保存Excel ----------------
save_path = "ST八钢指数日线数据.xlsx"
hs600581_df.to_excel(save_path, index=False)
print(f"\n✅ 数据已保存到文件：{save_path}")

# ---------------- 画收盘价走势图 ----------------
print("\n正在生成走势图...")
plt.figure(figsize=(12, 7))

# 这个接口的收盘价列名是 'close'，直接用就好
plt.plot(
    hs600581_df['date'], 
    hs600581_df['close'], 
    label='ST八钢指数收盘价', 
    color='#2E86AB', 
    linewidth=2
)

# 美化图表
plt.title('ST八钢指数历史收盘价走势', fontsize=18, pad=20)
plt.xlabel('日期', fontsize=12)
plt.ylabel('指数点位', fontsize=12)
plt.legend(fontsize=12)
plt.grid(alpha=0.3, linestyle='--')

# 旋转x轴日期标签，避免重叠
plt.xticks(rotation=45)
plt.tight_layout()  # 自动调整布局，防止标签被截断

# 保存图片
plt.savefig("ST八钢指数日线走势图.png", dpi=300, bbox_inches='tight')
print("✅ 走势图已保存为：ST八钢指数日线走势图.png")

# 显示图表
plt.show()

print("\n🎉 所有任务完成！")