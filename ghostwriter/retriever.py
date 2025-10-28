# ghostwriter/retriever.py

import numpy as np
from sentence_transformers import SentenceTransformer
from .indexer import load_index
from .utils import read_file_chunks

class Retriever:
    def __init__(self, repo_path: str):
        self.repo_path = repo_path
        self.index, self.meta = load_index(repo_path)
        self.embed_model = SentenceTransformer("all-MiniLM-L6-v2")

    def retrieve(self, query: str, top_k: int = 5):
        q_emb = self.embed_model.encode([query])[0]
        D, I = self.index.search(np.array([q_emb]), top_k)
        results = []
        for idx in I[0]:
            md = self.meta[idx]
            snippet = ""
            try:
                with open(md["file"], "r", encoding="utf-8", errors="ignore") as f:
                    lines = f.read().splitlines()
                    snippet = "\n".join(lines[md["start_line"]: md["end_line"]])
            except Exception:
                pass
            results.append({"snippet": snippet, "meta": md})
        return results
