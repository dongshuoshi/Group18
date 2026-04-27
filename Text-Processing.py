# -*- coding: utf-8 -*-
"""
【暴力强制过滤】绝对删除市场监管/执法/政策新闻
文件：原始数据.xlsx
"""
import pandas as pd
import opencc

# ===================== 【强制黑名单】命中=直接删除（含你这篇新闻所有关键词） =====================
BLACK_LIST = [
    # 简体（核心：这篇新闻的词全在这，命中就删）
    "国家市场监管总局", "市场监管总局", "市场监管", "铁拳行动", "专项行动",
    "查办案件", "打假", "侵权假冒", "监管为民", "平安广东", "平安建设",
    "法治广东", "综治中心", "普法宣传", "反诈宣讲", "专项执法", "监管部门",
    # 繁体
    "國家市場監管總局", "市場監管", "鐵拳行動", "專項行動", "平安建設",
    # 英文
    "market regulation", "special crackdown", "safe city", "law enforcement"
]

# ===================== 【白名单】只有这些才保留（诈骗案件） =====================
WHITE_LIST = [
    "被骗", "被騙", "遭骗", "遭騙", "受骗", "受騙", "诈骗案", "詐騙案",
    "scam", "fraud", "scammed", "defrauded", "victim"
]

# ===================== 工具 =====================
cc = opencc.OpenCC('t2s')
def clean_text(text):
    text = str(text).lower()
    return cc.convert(text)

# ===================== 核心逻辑（暴力！） =====================
def filter_news(text):
    text = clean_text(text)
    # 1. 命中黑名单 → 直接删
    for word in BLACK_LIST:
        if word in text:
            return False
    # 2. 命中白名单 → 保留
    for word in WHITE_LIST:
        if word in text:
            return True
    # 3. 都不命中 → 删
    return False

# ===================== 运行 =====================
if __name__ == "__main__":
    df = pd.read_excel("原始数据.xlsx")
    df = df.dropna(subset=["content"]).drop_duplicates("content")
    
    # 合并正文+英文
    df["total_text"] = df["content"].astype(str) + " " + df.get("translated_content", "").astype(str)
    # 强制过滤
    df_final = df[df["total_text"].apply(filter_news)].reset_index(drop=True)
    
    print(f"最终有效数据：{len(df_final)} 条")
    df_final.to_excel("最终纯净数据.xlsx", index=False)
    print("✅ 完成！这篇新闻已100%删除")