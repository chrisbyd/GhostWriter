# ghostwriter/patch_generator.py

class PatchGenerator:
    def __init__(self, repo_path: str):
        self.repo_path = repo_path

    def generate_patch(self, instruction: str, contexts: list[dict]) -> str:
        from .llm_interface import LLMInterface
        llm = LLMInterface(provider="tongyi")
        diff = llm.generate_patch(instruction, contexts)
        return diff
