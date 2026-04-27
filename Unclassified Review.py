import pandas as pd
from collections import Counter
import re
# 英文停用词（学术标准停用词表）
stop_words = {"i", "me", "my", "myself", "we", "our", "ours", "ourselves", "you", "your", "yours", "yourself", "yourselves", "he", "him", "his", "himself", "she", "her", "hers", "herself", "it", "its", "itself", "they", "them", "their", "theirs", "themselves", "what", "which", "who", "whom", "this", "that", "these", "those", "am", "is", "are", "was", "were", "be", "been", "being", "have", "has", "had", "having", "do", "does", "did", "doing", "a", "an", "the", "and", "but", "if", "or", "because", "as", "until", "while", "of", "at", "by", "for", "with", "about", "against", "between", "into", "through", "during", "before", "after", "above", "below", "to", "from", "up", "down", "in", "out", "on", "off", "over", "under", "again", "further", "then", "once", "here", "there", "when", "where", "why", "how", "all", "any", "both", "each", "few", "more", "most", "other", "some", "such", "no", "nor", "not", "only", "own", "same", "so", "than", "too", "very", "s", "t", "don", "now"}

unclassified_df = pd.read_excel("未分类数据_人工复核.xlsx")
print("【学术严谨版】未分类数据 实词高频词（已过滤停用词）")
def get_clean_words(texts):
    words = []
    for text in texts:
        if pd.isna(text): continue
        tokens = re.findall(r"[a-zA-Z\u4e00-\u9fa5]+", str(text).lower())
        tokens = [w for w in tokens if w not in stop_words and len(w) > 1]
        words.extend(tokens)
    return Counter(words).most_common(20)

for w, c in get_clean_words(unclassified_df["content"]):
    print(f"{w}: {c}")