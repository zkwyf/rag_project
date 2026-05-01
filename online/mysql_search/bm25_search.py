# 导包
from managers import mysql_manager as mm, redis_manager as rm
from rank_bm25 import BM25Okapi
import jieba
import numpy as np
class BM25Search:

    def __init__(self):
        # 1. 初始化mysql的问题管理类
        self.qm = mm.QuestionManager()
        # 2. 直接让redis的questions表形成了
        # 2， 同时形成一个BM25模型
        self.bm25 = self._init_bm25()

    def _init_bm25(self):

        # 先从redis里读取所有的questions,如果没有，再从mysql中加载
        questions = rm.QuestionCache.get_all_questions()
        if not questions:
            # 先从mysql中加载那一堆questions
            questions = self.qm.get_all_questions()
            # 2. 直接让redis的questions表形成了
            rm.QuestionCache.insert_questions(questions)
        # 2， 同时形成一个BM25模型
        # 先分词
        tokenizerd_questions = [jieba.lcut(q) for q in questions]
        return BM25Okapi(tokenizerd_questions)

    def _softmax(self,scores):
        exp_scores = np.exp(scores - np.max(scores))
        return exp_scores / exp_scores.sum()

    def search(self,query):
        answer = rm.AnswerCache.get_answer(query)
        if answer:
            return answer

        # 用bm25得到最高分的question
        scores = self.bm25.get_scores(jieba.lcut(query))
        # 先归一化一下
        scores = self._softmax(scores)
        # 得到最高的值所在的下标
        best_idx = int(scores.argmax())
        best_score = scores[best_idx]

        if best_score < 0.85:
            return None
        # 通过id得到question
        question = rm.QuestionCache.get_question_by_index(best_idx)
        answer = self.qm.get_anwear_by_question(question)

        # 把query和answer缓存起来
        rm.AnswerCache.set_answer(query,answer)

        return answer

if __name__ == "__main__":
    bs = BM25Search()
    a = bs.search("java运行数据库访问不了和jdk有关系吗？")
    print(a)