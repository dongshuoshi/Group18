# 一键拆分大文本，分批发给豆包
import pandas as pd

# 读取你的抽样样本
df = pd.read_excel("诈骗新闻_学术抽样样本.xlsx")

# 拆分份数（每份200条，拆5份）
split_num = 5
batch_size = len(df) // split_num

for i in range(split_num):
    # 切分每一批的内容
    start = i * batch_size
    end = start + batch_size if i != split_num-1 else len(df)
    batch_df = df.iloc[start:end]
    
    # 整理成可复制的文本
    batch_content = ""
    for idx, row in batch_df.iterrows():
        text_zh = str(row.get("content", ""))
        text_en = str(row.get("translated_content", ""))
        batch_content += f"【样本{idx+1}】\n中文：{text_zh}\n英文：{text_en}\n\n"
    
    # 保存成独立小文件
    with open(f"LLM分批文本_第{i+1}批.txt", "w", encoding="utf-8") as f:
        f.write(batch_content)
    
    print(f"✅ 已生成：LLM分批文本_第{i+1}批.txt")

print("\n全部拆分完成！你分5次，每次复制一个文件的内容发给豆包即可")