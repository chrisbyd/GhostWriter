# ghostwriter/config.py

import os

# 模型配置
DEFAULT_MODEL = os.getenv("GHOSTWRITER_MODEL", "qwen3-max")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
DASHSCOPE_API_KEY = os.getenv("DASHSCOPE_API_KEY")
# 向量索引目录名
INDEX_DIR_NAME = "ghost_index"

# 检索与分块超参数
CHUNK_SIZE = 200
CHUNK_STRIDE = 100
TOP_K = 5

# 工具名（与 tools 中定义对应）
TOOL_RETRIEVE = "code_retrieve"
TOOL_PATCH = "generate_patch_tool"

TONGYI_API_KEY = os.getenv("TONGYI_API_KEY")
TONGYI_BASE_URL = os.getenv("TONGYI_BASE_URL")
