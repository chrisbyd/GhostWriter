

#from langchain.chat_models import ChatOpenAI
from langchain_openai import ChatOpenAI
from langchain.agents import  create_agent
from langchain_community.chat_models import ChatTongyi
from langchain_core.prompts import PromptTemplate
from .tools import code_retrieve, generate_patch_tool
from .config import TOOL_RETRIEVE, TOOL_PATCH, DEFAULT_MODEL

def build_agent(repo_path: str):
    """
    构造一个 ReAct Agent，能够根据输入指令决定是否检索、生成 patch 等。
    使用 langchain.agents.react.agent.create_react_agent。
    """
    # 初始化 LLM，这里以 OpenAI Chat 模型为例
    llm = ChatTongyi(model=DEFAULT_MODEL, temperature=0)

    # 准备工具列表（Tool 对象），与 code_retrieve 和 generate_patch_tool 对应
    tools = [code_retrieve, generate_patch_tool]


    # system_prompt = (
    #     "你是 GhostWriter Agent，以下是可用工具：\n"
    #     "{tools}\n\n"
    #     "当用户输入是“问代码逻辑 / 不修改”类问题时应调用 {code_retrieve}。"
    #     "当用户明确提出“加类型注释 / 修复 / 重构 / 修改”类意图时应调用 {generate_patch_tool}。"
    # )
    system_prompt = (
        "你是 GhostWriter Agent。用户会向你提问代码逻辑、修复、重构、类型注释等问题。 \
        若问题是“理解、说明、查询”类，你应首先调用 tools 中的 code_retrieve。  \
          若问题是“修复、重构、补丁”类，你应调用 generate_patch_tool。  \
              注意：你必须判断用户意图，而不是系统预设一个工具。")

    agent = create_agent(
        model=llm,
        tools=tools,
        # 你可以传入提示 template 作为 prompt 参数（此处假定无法传 prompt，则跳过）
        # prompt=react_prompt,
        system_prompt = system_prompt
    )

    return agent
