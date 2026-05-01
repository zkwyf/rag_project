from transformers import AutoModelForSequenceClassification,AutoTokenizer
from peft import PeftModel
# pip install transformers
# pip install peft
from datas import filepaths as fp
import os
import torch
device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')

BASE_MODEL_PATH = os.path.join(fp.MODELS_DIR, 'Qwen3-0.6B')
LORA_PATH = os.path.join(fp.MODELS_DIR,  'lora_qwen3_06b_classifier')
# 低秩矩阵分解

def get_model():
    base_model = AutoModelForSequenceClassification.from_pretrained(BASE_MODEL_PATH, pad_token_id=0,num_labels=3)
    peft_model = PeftModel.from_pretrained(base_model, LORA_PATH).to(device)
    return peft_model

class Classifier:

    def __init__(self):
        self.model = get_model()
        self.model.eval() # 设置为评估模式,好处是禁用一些不利于评估但有利于训练的模型层，例如dropout
        self.tokenizer = AutoTokenizer.from_pretrained(BASE_MODEL_PATH)

    def predict(self,text):
        # 编码文本
        inputs = self.tokenizer(
            text,
            return_tensors="pt",
            #truncation=True,
            #max_length=1024,
        ).to(self.model.device)

        #[1,3,62,32,1,3,4]

        with torch.no_grad():
            outputs = self.model(**inputs) # 前向传播
            # logits: 未经softmax前的张量
            probs = torch.softmax(outputs.logits, dim=-1) # 获取概率
            predicted_class = torch.argmax(probs, dim=-1).item() # 获取预测的索引
            confidence = torch.max(probs).item() # 获取置信度

        return {
            "text": text,
            "predicted_index": predicted_class, # 预测的索引, 索引含义：0-闲聊。1。通用知识，2-特定知识，
            "confidence": round(confidence, 4),
        }


    # 得到query的类型,1要走rag,0是LLM直接输出
    def get_query_type(self,query):
        results = self.predict(query)
        # 只有预测为特定知识且置信度大于70%时，才返回2, 否则返回0
        if results['predicted_index'] == 2 and results['confidence'] > 0.7:
            return 1
        else:
            return 0


if __name__ == "__main__":
    classifier = Classifier()

    r = classifier.get_query_type("你好吗")
    print(r)