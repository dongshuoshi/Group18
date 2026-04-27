import pandas as pd
import random

# 正确固定随机种子，全新400条样本
random.seed(888)

# 读取清洗好的纯净数据
df = pd.read_excel("最终纯净数据.xlsx")
print(f"纯净数据总数：{len(df)} 条")

# 重新随机抽取 400 条
sample_400 = df.sample(n=400, random_state=888).reset_index(drop=True)

# ❌ 不精简、不压缩、保留完整原文格式
full_text = ""
for idx, row in sample_400.iterrows():
    zh_content = str(row["content"]).strip()
    en_content = str(row.get("translated_content", "")).strip()
    full_text += f"【样本{idx+1}】\n中文内容：{zh_content}\n英文内容：{en_content}\n\n"

# 保存完整样本表 + 完整未精简文本
sample_400.to_excel("全新_400条_完整样本.xlsx", index=False)
with open("全新_400条_完整原文.txt", "w", encoding="utf-8") as f:
    f.write(full_text)

print("✅ 重抽400条完成")
print("✅ 全程无精简、无压缩、保留完整原文")
print("📁 文件：全新_400条_完整样本.xlsx")