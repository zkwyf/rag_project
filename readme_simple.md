### 项目简要说明（readme_simple）

本项目为一个空白起步的 RAG（Retrieval-Augmented Generation）项目骨架，包含离线数据处理、向量库管理、LLM 连接、文档读取与切分等基础模块，以及 Milvus 学习示例脚本。

---

### 目录结构

```
rag_project_empty/
  conn/     # 负责连接各个服务，可以跨项目共用
    llms.py  # 调用LLM接口
    milvus_conn.py  # Milvus 连接初始化与基础配置
  datas/  # 负责放数据的
    filepaths.py  # 项目内数据与输出路径常量
  managers/   # 管理各个数据库的文件夹
    vectorstore.py  # 向量库管理（建库/插入/检索/索引）
  offline/   # 管理离线处理的脚本
    insert2milvus/  # 离线插入向量数据库
      doc_process.py  # 文档解析/切分
      insert2milvus.py  # 批量写入向量与元数据到 Milvus
  utils/   # 工具文件夹，里面的脚本是可以跨项目共用的
    doc_utils/ # 文档相关的工具
      doc_reader_utils.py  # 文档读取
      text_splitters_utils.py  # 文本切分
    general_utils/ # 全局工具
      globle_util.py  # 全局辅助
```

---

### 使用提示（简）

- 环境安装：
  - 建议使用虚拟环境，并通过 `pip install -r requirement.txt` 安装依赖。
- 离线入库：
  - 根据需要调整 `datas/filepaths.py` 中的路径；
  - 运行 `offline/insert2milvus/insert2milvus.py` 完成文档处理与向量入库。
- 在线检索：
  - 后续可在 `online/` 中新增服务脚本，调用 `managers/vectorstore.py` 与 `conn/llms.py` 实现 RAG 查询。


