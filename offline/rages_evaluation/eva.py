import ragas
from ragas.metrics import faithfulness,answer_relevancy,context_precision,context_recall
from conn import llms
from ragas.dataset_schema import EvaluationDataset # 测试数据格式
import json

# 1. 加载数据集输出列表
with open("datas/rag_evaluate_data.json", "r", encoding="utf-8") as f:
    datas = json.load(f)[:3]
dataset = EvaluationDataset.from_list(datas)



# 2. 评估
results = ragas.evaluate(
    dataset=dataset,
    metrics=[
        faithfulness,
        answer_relevancy,
        context_precision,
        context_recall
    ],
    llm=llms.get_deepseek(),
    embeddings=llms.get_embeddings_model()
)

# 3 保存报告
# 全数据报告
df = results.to_pandas()
df.to_csv("reports1/ragas_evaluation_results.csv", encoding='gbk')
# 各个指标平均值的报告
json.dump(json.loads(results.__str__().replace("'", '"')), open("reports1/total_scores.json", "w+"))