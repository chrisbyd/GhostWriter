#

import os
import requests
import json
from .config import DEFAULT_MODEL, OPENAI_API_KEY, TONGYI_API_KEY, TONGYI_BASE_URL

try:
    import openai
except ImportError:
    openai = None

class LLMInterface:
    """
    支持两种 LLM 提供者：openai 与 tongyi（阿里通义千问）。
    provider 参数决定使用哪一个。
    """
    def __init__(self, provider: str = "openai"):
        self.provider = provider.lower()
        if self.provider == "openai":
            if OPENAI_API_KEY is None:
                raise ValueError("需要设置环境变量 OPENAI_API_KEY")
            if openai is None:
                raise ImportError("openai 包未安装")
            openai.api_key = OPENAI_API_KEY
            self.model = DEFAULT_MODEL
        elif self.provider == "tongyi":
            if TONGYI_API_KEY is None:
                raise ValueError("需要设置环境变量 TONGYI_API_KEY")
            if TONGYI_BASE_URL is None:
                raise ValueError("需要设置环境变量 TONGYI_BASE_URL")
            self.model = DEFAULT_MODEL
            self.base_url = TONGYI_BASE_URL
        else:
            raise ValueError(f"未知 provider: {provider}")

    def chat(self, query: str, contexts: list[dict]) -> str:
        ctx_text = "\n\n".join([
            f"文件 {c['meta']['file']} (行 {c['meta']['start_line']}-{c['meta']['end_line']}):\n{c['snippet']}"
            for c in contexts
        ])
        prompt = (
            f"你是一个精通代码的专家。下面是与用户问题相关的代码上下文：\n"
            f"{ctx_text}\n\n"
            f"用户问：{query}\n"
            f"请基于上下文给出清晰、准确的回答。"
        )

        if self.provider == "openai":
            resp = openai.ChatCompletion.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.0
            )
            return resp.choices[0].message.content.strip()

        elif self.provider == "tongyi":
            url = f"{self.base_url}/chat/completions"
            payload = {
                "model": self.model,
                "messages": [
                    {"role": "user", "content": prompt}
                ],
                "temperature": 0.0
            }
            headers = {
                "Authorization": f"Bearer {TONGYI_API_KEY}",
                "Content-Type": "application/json"
            }
            r = requests.post(url, json=payload, headers=headers)
            r.raise_for_status()
            data = r.json()
            # 通义千问返回结构可能类似 OpenAI
            return data["choices"][0]["message"]["content"].strip()

    def generate_patch(self, instruction: str, contexts: list[dict]) -> str:
        ctx_text = "\n\n".join([
            f"文件 {c['meta']['file']} (行 {c['meta']['start_line']}-{c['meta']['end_line']}):\n{c['snippet']}"
            for c in contexts
        ])
        prompt = (
            f"你是一个代码重构 / 补丁生成专家。以下是代码上下文：\n"
            f"{ctx_text}\n\n"
            f"用户希望：{instruction}\n"
            f"请以 unified diff 格式输出补丁 (diff)，只显示被修改的部分，不要输出整文件。"
        )

        if self.provider == "openai":
            resp = openai.ChatCompletion.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.0
            )
            return resp.choices[0].message.content.strip()

        elif self.provider == "tongyi":
            url = f"{self.base_url}/chat/completions"
            payload = {
                "model": self.model,
                "messages": [
                    {"role": "user", "content": prompt}
                ],
                "temperature": 0.0
            }
            headers = {
                "Authorization": f"Bearer {TONGYI_API_KEY}",
                "Content-Type": "application/json"
            }
            r = requests.post(url, json=payload, headers=headers)
            r.raise_for_status()
            data = r.json()
            return data["choices"][0]["message"]["content"].strip()
