from ragas import evaluate

result = evaluate(
    dataset=数据,
    metrics=[评估指标列表],
    llm=大语言模型,
    embeddings=embedding模型
)
