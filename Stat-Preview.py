import pandas as pd
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings('ignore')

# ===================== 1. 【关键】修复中文乱码的字体配置 =====================
# 兼容Windows/Mac/Linux的中文字体
plt.rcParams['font.sans-serif'] = [
    'SimHei',       # Windows 黑体
    'Noto Sans SC', # Linux/Mac 通用中文字体
    'WenQuanYi Zen Hei',
    'Arial Unicode MS'
]
plt.rcParams['axes.unicode_minus'] = False  # 解决负号显示问题
plt.rcParams['figure.dpi'] = 300  # 论文高清300DPI

# ===================== 2. 读取【三语终极版】分类数据 =====================
df = pd.read_excel("【三语终极版】全量数据分类结果.xlsx")
# 数据清洗：剔除空值
df = df[(df['诈骗一级分类'].notna()) & (df['诈骗二级分类'].notna())]

# ===================== 3. 一级分类统计结果 =====================
print("=" * 80)
print("📊 跨境诈骗一级分类统计")
level1_count = df['诈骗一级分类'].value_counts()
print(level1_count)

# ===================== 4. 二级分类统计（核心：一级下二级分布） =====================
print("\n📊 各一级分类下二级分类详细统计")
level2_detail = df.groupby(['诈骗一级分类', '诈骗二级分类'], as_index=False).size()
level2_detail.columns = ["一级分类", "二级分类", "样本数量"]
print(level2_detail.to_string(index=False))
print("=" * 80)

# ===================== 5. 论文专用可视化图表（中文已修复） =====================
# 图1：一级分类数量柱状图
plt.figure(figsize=(12, 6))
level1_count.plot(kind='bar', color='#1f77b4', width=0.7)
plt.title('跨境诈骗一级分类数量分布', fontsize=14, pad=20)
plt.xlabel('诈骗类型', fontsize=12)
plt.ylabel('新闻样本数量', fontsize=12)
plt.xticks(rotation=15, ha='right')
plt.tight_layout()
plt.savefig("一级分类柱状图.png", dpi=300, bbox_inches='tight')

# 图2：一级分类占比饼图
plt.figure(figsize=(10, 8))
level1_count.plot(kind='pie', autopct='%1.1f%%', startangle=90, cmap='Set3')
plt.title('跨境诈骗一级分类占比分布', fontsize=14)
plt.ylabel('')
plt.tight_layout()
plt.savefig("一级分类饼图.png", dpi=300, bbox_inches='tight')

# 图3：二级分类分组柱状图（论文核心图）
plt.figure(figsize=(16, 8))
pivot_table = level2_detail.pivot(index='二级分类', columns='一级分类', values='样本数量')
pivot_table.plot(kind='bar', colormap='coolwarm', width=0.8)
plt.title('各一级分类下二级诈骗类型数量分布', fontsize=14, pad=20)
plt.xlabel('二级诈骗类型', fontsize=12)
plt.ylabel('样本数量', fontsize=12)
plt.xticks(rotation=45, ha='right')
plt.legend(title='一级分类', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.savefig("二级分类分组柱状图.png", dpi=300, bbox_inches='tight')

print("✅ 全部执行完成！")
print("📁 生成文件：")
print("1. 一级分类柱状图.png")
print("2. 一级分类饼图.png")
print("3. 二级分类分组柱状图.png")
print("\n💡 所有图表均为300DPI高清，中文已修复，可直接插入论文！")