import pandas as pd
import re

# ===================== 【终极三语关键词库】简+繁+英 全覆盖 =====================
classification_rules = {
    "权威仿冒与身份欺诈类诈骗": {
        "公职/机构身份仿冒": {
            "简": ["公检法", "政府", "海关", "医保", "社保", "警察", "法院", "检察院"],
            "繁": ["公檢法", "政府", "海關", "醫保", "社保", "警察", "法院", "檢察院"],
            "en": ["government", "official", "impersonate", "police", "court", "custom"]
        },
        "金融身份仿冒": {
            "简": ["银行", "银联", "监管", "金融办"],
            "繁": ["銀行", "銀聯", "監管", "金融辦"],
            "en": ["bank", "financial", "regulator", "unionpay"]
        }
    },
    "情感诱导与社交工程类诈骗": {
        "婚恋/情感杀猪盘": {
            "简": ["杀猪盘", "婚恋", "交友", "恋爱", "情感"],
            "繁": ["殺豬盤", "婚戀", "交友", "戀愛", "情感"],
            "en": ["romance scam", "catfish", "dating", "love fraud"]
        },
        "兼职/刷单/招聘诱导": {
            "简": ["兼职", "刷单", "招聘", "入职", "返利"],
            "繁": ["兼職", "刷單", "招聘", "入職", "返利"],
            "en": ["part-time", "job scam", "review scam", "bonus"]
        }
    },
    "网络钓鱼与技术攻击类诈骗": {
        "钓鱼链接/仿冒APP": {
            "简": ["钓鱼", "链接", "仿冒", "APP", "网站"],
            "繁": ["釣魚", "鏈接", "仿冒", "APP", "網站"],
            "en": ["phishing", "link", "fake app", "clone site"]
        },
        "AI合成/技术攻击": {
            "简": ["AI换脸", "语音克隆", "木马", "盗号"],
            "繁": ["AI換臉", "語音克隆", "木馬", "盜號"],
            "en": ["deepfake", "voice clone", "trojan", "hack"]
        }
    },
    "虚假投资与金融牟利类诈骗": {
        "虚拟货币/理财诈骗": {
            "简": ["投资", "理财", "虚拟货币", "比特币", "USDT"],
            "繁": ["投資", "理財", "虛擬貨幣", "比特幣", "USDT"],
            "en": ["investment", "crypto", "bitcoin", "usdt"]
        },
        "庞氏/保证金连环骗": {
            "简": ["庞氏", "分红", "保证金", "解冻金"],
            "繁": ["龐氏", "分紅", "保證金", "解凍金"],
            "en": ["ponzi", "deposit", "withdrawal", "unfreeze"]
        }
    },
    "黑产协作与洗钱套现类诈骗": {
        "跑分/洗钱/资金骡子": {
            "简": ["跑分", "洗钱", "资金骡子", "套现"],
            "繁": ["跑分", "洗錢", "資金騾子", "套現"],
            "en": ["money laundering", "mule", "cash out"]
        },
        "黑产/空壳公司": {
            "简": ["黑产", "空壳公司", "赃款", "信息贩卖"],
            "繁": ["黑產", "空殼公司", "贓款", "信息販賣"],
            "en": ["black market", "shell company", "dirty money"]
        }
    }
}

# ===================== 三语智能匹配函数 =====================
def classify(text):
    if pd.isna(text):
        return "未分类", "未分类"
    text = str(text).lower()
    max_score = 0
    final_lv1 = "未分类"
    final_lv2 = "未分类"

    # 遍历所有三语关键词
    for lv1, lv2_dict in classification_rules.items():
        for lv2, lang_dict in lv2_dict.items():
            # 合并简繁英所有关键词
            all_keywords = lang_dict["简"] + lang_dict["繁"] + lang_dict["en"]
            score = 0
            for kw in all_keywords:
                if re.search(kw.lower(), text):
                    score += 1
            # 最高分匹配
            if score > max_score:
                max_score = score
                final_lv1 = lv1
                final_lv2 = lv2
    return final_lv1, final_lv2

# ===================== 执行全量打标 =====================
if __name__ == "__main__":
    # 读取你的原始数据
    df = pd.read_excel("最终纯净数据.xlsx")
    
    # 自动生成一级+二级分类
    df[["诈骗一级分类", "诈骗二级分类"]] = df["content"].apply(lambda x: pd.Series(classify(x)))
    
    # 保存完整分类数据
    df.to_excel("【三语终极版】全量数据分类结果.xlsx", index=False)
    
    # 导出未分类数据（人工复核）
    unclassified = df[df["诈骗一级分类"] == "未分类"]
    unclassified.to_excel("未分类数据_人工复核.xlsx", index=False)

    # 打印统计结果
    print("✅ 三语分类打标完成！")
    print("📊 分类统计：")
    print(df["诈骗一级分类"].value_counts())