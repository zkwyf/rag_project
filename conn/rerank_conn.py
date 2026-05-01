import torch
from datas import filepaths as fp
from sentence_transformers import CrossEncoder # 交叉编码
device = "cuda" if torch.cuda.is_available() else "cpu"

class ReRank:

    def __init__(self):
        self.CrossEncoder = CrossEncoder(fp.BGE_RERANK_PATH, device=device)

    # 探索如何用rerank模型获取相似度
    def rerank(self,query, docs):
        # list[tuple[str, str]]
        pairs = [(query, doc) for doc in docs]
        scores = self.CrossEncoder.predict(pairs)
        rerank_docs = [doc for _, doc in sorted(zip(scores, docs), reverse=True)]
        return rerank_docs

if __name__ == '__main__':
    rerank_model = ReRank()
    query = "如何使用langchain"
    doc1 = "今天天气很好"
    doc2 = "langchain是一个工具"
    docs = [doc1, doc2]
    print(rerank_model.rerank(query, docs))
