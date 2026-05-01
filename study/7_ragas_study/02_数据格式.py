from ragas.dataset_schema import EvaluationDataset

data = [
    {
        "user_input": "什么是机器学习?",
        "retrieved_contexts": ["机器学习是人工智能的一个分支", "机器学习让计算机从数据中学习"], # 向量检索结果
        "response": "机器学习是让计算机从数据中学习模式的技术", # rag系统的回复
        "reference": "机器学习是AI的分支，通过算法从数据学习" # 人工标注
    },
    {
        "user_input": "Python 的特点是什么?",
        "retrieved_contexts": ["Python 是一种高级编程语言", "Python 以简洁易读著称"],
        "response": "Python 简洁易读且拥有丰富的库",
        "reference": "Python 以简洁语法和强大生态著称"
    }
]

dataset = EvaluationDataset.from_list(data)
print(dataset)

