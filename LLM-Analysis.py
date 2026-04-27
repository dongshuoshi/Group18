import pandas as pd
import json
import time
from http import client

# 你的API Key
DASHSCOPE_API_KEY = "sk-7ef56e8ca36e4850ab6b0da1e3e9365d"
MODEL_NAME = "qwen-plus"

SYSTEM_PROMPT = """
你是犯罪学学术研究助理，依托四大维度分析：
1. 犯罪实施方式 2. 被害人操纵逻辑 3. 技术依赖 4. 牟利模式
只提取细分诈骗手法、作案细节、行为特征，禁止自行划分一级大类，逐条细化罗列。
"""

def qwen_chat(system_content, user_content):
    conn = client.HTTPSConnection("dashscope.aliyuncs.com")
    # ✅ 修正请求格式，符合通义千问API规范
    payload = json.dumps({
        "model": MODEL_NAME,
        "input": {
            "messages": [
                {"role": "system", "content": system_content},
                {"role": "user", "content": user_content}
            ]
        },
        "parameters": {
            "temperature": 0.2
        }
    })
    headers = {
        "Authorization": f"Bearer {DASHSCOPE_API_KEY}",
        "Content-Type": "application/json"
    }
    conn.request(
        "POST",
        "/api/v1/services/aigc/text-generation/generation",
        payload,
        headers
    )
    response = conn.getresponse()
    response_body = response.read().decode("utf-8")
    print(f"API返回：{response_body}")  # 方便调试
    result = json.loads(response_body)
    return result.get("output", {}).get("text", "API错误")

# 读取数据
df = pd.read_excel("全新_400条_完整样本.xlsx")
df["content"] = df["content"].fillna("")
df["translated_content"] = df["translated_content"].fillna("")

batch_size = 30
all_results = []

print("开始分析 400 条样本，共分 14 批")
for i in range(0, len(df), batch_size):
    current_batch = df.iloc[i:i+batch_size]
    batch_text = ""
    for _, row in current_batch.iterrows():
        batch_text += f"中文：{row['content']}\n英文：{row['translated_content']}\n\n"
    
    batch_num = i // batch_size + 1
    print(f"📌 正在处理第 {batch_num} 批")
    try:
        analysis = qwen_chat(SYSTEM_PROMPT, batch_text)
        all_results.append(f"【第{batch_num}批结果】\n{analysis}\n")
        print(f"✅ 第 {batch_num} 批处理完成")
    except Exception as e:
        error_msg = f"❌ 第{batch_num}批处理失败：{str(e)}"
        all_results.append(error_msg)
        print(error_msg)
    
    time.sleep(1.5)

# 保存结果
final_result = "\n" + "="*50 + "\n".join(all_results)
with open("诈骗样本_400条_最终分析结果.txt", "w", encoding="utf-8") as f:
    f.write(final_result)

print("\n🎉 全部任务完成！")
print("📄 结果文件：诈骗样本_400条_最终分析结果.txt")