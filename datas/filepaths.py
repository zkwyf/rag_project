import os

ROOT = os.path.dirname(__file__) # 返回是当前脚本所在目录的绝对路径
PDF_DIR = os.path.join(ROOT, "files/pdfs")

MODELS_DIR = os.path.join(ROOT, "models")
BGE_M3 = os.path.join(MODELS_DIR, "bge-m3")
BGE_BASE_ZH = os.path.join(MODELS_DIR,"bge-base-zh-v1.5")
BGE_RERANK_PATH = os.path.join(MODELS_DIR, "bge-reranker-base")

LOGS_DIR = os.path.join(ROOT, "logs")

JPCSV = os.path.join(ROOT, "files/JP学科知识问答.csv")
