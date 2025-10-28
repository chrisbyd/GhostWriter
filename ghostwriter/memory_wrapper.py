# ghostwriter/memory_wrapper.py

from langchain.memory import ConversationBufferMemory
from langchain.memory import CombinedMemory
from langchain.memory import BaseMemory
from typing import Optional

class GhostMemory(BaseMemory):
    """
    一个简单的 Memory 实现，把用户提问 + agent 回答记录下来，
    Agent 后续 prompt 可以通过 memory 拉取历史对话。
    可作为 LangChain agent 的 memory 参数。
    """

    memory_key: str = "history"

    def __init__(self, memory: Optional[BaseMemory] = None):
        """
        如果传入 memory（比如 ConversationBufferMemory），则组合使用；
        否则就使用内建 ConversationBufferMemory。
        """
        if memory is None:
            memory = ConversationBufferMemory(memory_key=self.memory_key)
        self.inner_memory = memory

    @property
    def memory_variables(self):
        # 返回 prompt 期望用到的 memory 变量名列表
        # 这里代理 prompt 模板里若用 {history} 就要返回 ["history"]
        return [self.memory_key]

    def load_memory_variables(self, inputs: dict) -> dict:
        """
        给定当前输入（inputs），返回一个 dict，mapping memory_key 到其值，
        用于填入 prompt 模板中
        """
        return {self.memory_key: self.inner_memory.load_memory_variables(inputs).get(self.memory_key, "")}

    def save_context(self, inputs: dict, outputs: dict):
        """
        把本轮 (input, output) 对话加入 memory。
        inputs: 包含用户输入 (通常 key 为 "input")
        outputs: 包含 agent 或 LLM 输出 (通常 key为 "output" 或 "text")
        """
        # 这里假设 outputs 有 key "output"（根据你 agent 接口而定）
        user_input = inputs.get("input")
        agent_output = outputs.get("output") or outputs.get("text")
        if user_input is None or agent_output is None:
            return
        # 用 inner_memory 保存对话
        self.inner_memory.save_context({"input": user_input}, {"output": agent_output})

