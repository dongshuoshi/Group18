import pandas as pd
import numpy as np

# ======================================
# 1. 基础配置（学术规范：固定随机种子，可复现）
# ======================================
np.random.seed(42)  # 固定种子，任何人运行结果一致
total_sample = 100  # 总抽样数量
input_file = "未分类数据_人工复核.xlsx"
output_file = "【学术复核】未分类分层抽样100条.xlsx"

# ======================================
# 2. 读取数据 + 标准化语言字段（解决ZH/zh混乱）
# ======================================
df = pd.read_excel(input_file)
# 统一语言格式：ZH → zh，消除大小写差异
df["language"] = df["language"].str.lower()
# 只保留需要的列，精简表格
df_clean = df[["language", "content"]].copy()

print("="*60)
print("标准化后 未分类数据语言分布：")
print(df_clean["language"].value_counts())
print("="*60)

# ======================================
# 3. 按比例分层随机抽样（学术标准分层抽样）
# ======================================
def stratified_sample(df, group_col, n_total):
    """
    按分组比例分层抽样
    :param df: 数据集
    :param group_col: 分层列（这里是language）
    :param n_total: 总样本数
    """
    # 计算每层的数量占比
    group_counts = df[group_col].value_counts()
    group_ratios = group_counts / group_counts.sum()
    
    # 按比例分配抽样数量（保证总和=100）
    sample_n = (group_ratios * n_total).round().astype(int)
    # 修复四舍五入误差，确保总数严格100
    diff = n_total - sample_n.sum()
    sample_n.iloc[0] += diff

    # 执行分层抽样
    samples = []
    for group, n in sample_n.items():
        group_df = df[df[group_col] == group]
        sample = group_df.sample(n=min(n, len(group_df)), random_state=42)
        samples.append(sample)
    
    return pd.concat(samples, ignore_index=True)

# 执行抽样
sample_df = stratified_sample(df_clean, "language", total_sample)

# ======================================
# 4. 生成专业复核表格（带人工填写列）
# ======================================
sample_df.insert(0, "抽样序号", range(1, len(sample_df)+1))
sample_df["人工复核分类"] = ""  # 手动填写分类
sample_df["复核备注"] = ""      # 标注原因（如：无具体类型/漏标）

# 保存复核表
sample_df.to_excel(output_file, index=False)

# ======================================
# 5. 输出抽样结果统计
# ======================================
print("✅ 分层抽样完成！")
print(f"📄 复核文件：{output_file}")
print("\n📊 抽样语言分布（100条）：")
print(sample_df["language"].value_counts())
print("\n💡 复核说明：")
print("1. 仅在「人工复核分类」列填写：5大类名称 / 未分类")
print("2. 无具体诈骗类型 → 填「未分类」")
print("3. 发现漏标 → 填写对应分类+备注")
print("="*60)