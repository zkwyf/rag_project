
# 下载模型
#model_id = "Qwen/Qwen3-0.6B"
model_id = "BAAI/bge-m3"
#local_dir = "./models/Qwen3-0.6B"
local_dir = "./models/bge-m3"
# 方法1：使用huggingface_hub的Python接口
from huggingface_hub import snapshot_download

snapshot_download(repo_id=model_id,local_dir=local_dir)

print(f"模型已下载到: {local_dir}")


