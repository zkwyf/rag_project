from online.rag_system import rag_final
import json
from tqdm import tqdm
'''
需求：生成用以ragas评估的数据

1. 加载datas.json里的数据，遍历调用rag_final.py里的刚刚写的方法。
2. 得到返回的那两个值(上下问，模型的返回),加入到数据中。
3. 顺便改下原key
4. 保存
'''

def process():
    # 1. 加载datas.json里的数据，
    with open("datas/datas.json", "r", encoding="utf-8") as f:
        datas = json.load(f)

    # 1.5 遍历调用rag_final.py里的刚刚写的方法。
    # 所以先实例化rag系统实例
    rs = rag_final.RagSystem()
    for d in tqdm(datas):
        response, contexts = rs.query_for_evaluate(d['question'])
        # 2. 得到返回的那两个值(上下问，模型的返回),加入到数据中。
        d['response'] = response
        d['retrieved_contexts'] = contexts
        # 3. 顺便改下原key
        d['user_input'] = d.pop('question') # 修改key,通过pop删除原本的key，
        # 但是pop返回被删除的value,用新的key接收，以达到换key的效果
        d['reference'] = d.pop('ground_truth')

    # 4. 保存
    with open("datas/rag_evaluate_data.json", "w+", encoding="utf-8") as f:
        json.dump(datas, f, ensure_ascii=False, indent=4)


if __name__ == "__main__":
    process()