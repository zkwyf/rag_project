from rank_bm25 import BM25Okapi
import jieba

# 文档集合
corpus = [
    "苹果是一种水果，很好吃",
    "苹果 公司 生产 iPhone 手机",
    "香蕉是黄色的水果",
    "水果市场有很多种水果",
    "手机是现代人必备的通讯工具"
]

# 中文分词处理
tokenized_corpus = [list(jieba.cut(doc)) for doc in corpus]
print(tokenized_corpus)
# 创建BM25模型
bm25 = BM25Okapi(tokenized_corpus)

# 查询
query = "香蕉是黄色的水果"
tokenized_query = list(jieba.cut(query))

# 计算得分
doc_scores = bm25.get_scores(tokenized_query)
print("各文档得分:", doc_scores)



zzzzzzzzzzzzzzzzzzzzzzz
# 获取排名前N的结果
top_n = bm25.get_top_n(tokenized_query, corpus, n=3)
print(top_n)
