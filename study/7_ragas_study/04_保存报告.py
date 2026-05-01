from ragas import evaluate
from ragas.metrics import (
    faithfulness,
    answer_similarity,
    answer_relevancy,
    context_precision,
    context_recall
)
from conn.llms import get_deepseek,get_embeddings_model
from ragas.dataset_schema import EvaluationDataset

data = [
    {
        "user_input": "什么是机器学习?",
        "retrieved_contexts": ["机器学习是人工智能的一个分支", "机器学习让计算机从数据中学习"],
        "response": "机器学习是让计算机从数据中学习模式的技术",
        "reference": "机器学习是AI的分支，通过算法从数据学习"
    },
    {
        "user_input": "Python 的特点是什么?",
        "retrieved_contexts": ["Python 是一种高级编程语言", "Python 以简洁易读著称"],
        "response": "Python 简洁易读且拥有丰富的库",
        "reference": "Python 以简洁语法和强大生态著称"
    }
]

dataset = EvaluationDataset.from_list(data)

# 4. 执行评估
# 调用evaluate函数，传入数据集、评估指标、LLM模型和嵌入模型
result = evaluate(
    # 传入转换好的Dataset对象
    dataset=dataset,
    # 指定使用的评估指标列表
    metrics=[
        #faithfulness,  # 忠实度：答案是否基于上下文
        answer_similarity,  # 答案相似度：答案是否与问题相同
        answer_relevancy,  # 答案相关性：答案与问题的匹配度
        #context_precision,  # 上下文相关性：上下文是否仅包含相关信息
        #context_recall  # 上下文召回率：上下文是否包含所有必要信息
    ],
    llm=get_deepseek(),
    embeddings=get_embeddings_model()
)

import json

with open("total_scores.json", "w+") as f:
    json.dump(json.loads(result.__str__().replace("'", '"')),f)

result_df = result.to_pandas() # 把评估结果转换成DataFrame，是所有样本的独立分数
result_df.to_csv("ragas_evaluation_results.csv", encoding='gbk')