# ghostwriter/tools.py

from .repo_manager import ensure_repo
from .retriever import Retriever
from .patch_generator import PatchGenerator
from typing_extensions import Annotated
from langchain_core.tools import tool, InjectedToolArg
from langchain.tools import tool, ToolRuntime


@tool
def code_retrieve(
    query: str,
    runtime: ToolRuntime
) -> list[dict]:
    """
    检索 repo_path 中与 query 相关的代码片段。
    """
    repo_path = runtime.context
    print("DEBUG: code_retrieve called with repo_path =", repo_path)

    # 确保 repo 已经在本地
    _ = ensure_repo(repo_path)
    print(f"Successfully called the code retrieval with parameter {repo_path}")
    retriever = Retriever(repo_path)
    print("Successfully called the code retrieval")
    return retriever.retrieve(query)




@tool
def generate_patch_tool(query: str, runtime: ToolRuntime) -> str:
    """
    在 repo_path 下，基于 instruction + 上下文生成 diff 补丁。
    """
    repo_path = runtime.context

    _ = ensure_repo(repo_path)
    retriever = Retriever(repo_path)
    # 可以根据 instruction 构造 query，例如 “instruction”本身或 “修复 + 指令”
    contexts = retriever.retrieve(query)

    # 可选：如果 contexts 为空，给出提示
    if not contexts:
        return "未找到相关代码上下文，无法生成补丁。"
    pg = PatchGenerator(repo_path)
    print("Successfully called the patch generation tool")
    return pg.generate_patch(query, contexts)
