# ghostwriter/indexer.py

import os
import json
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

from .utils import list_code_files, read_file_chunks
from .config import INDEX_DIR_NAME, CHUNK_SIZE, CHUNK_STRIDE

MODEL_NAME = "all-MiniLM-L6-v2"

def build_index(repo_path: str):
    files = list_code_files(repo_path)
    chunks = []
    meta = []
    for f in files:
        for chunk_text, chunk_meta in read_file_chunks(f, CHUNK_SIZE, CHUNK_STRIDE):
            chunks.append(chunk_text)
            meta.append(chunk_meta)
    if not chunks:
        raise RuntimeError("No code chunks found to index.")
    model = SentenceTransformer(MODEL_NAME)
    embeddings = model.encode(chunks, show_progress_bar=True)
    dim = embeddings.shape[1]
    index = faiss.IndexFlatL2(dim)
    index.add(np.array(embeddings))

    idx_dir = os.path.join(repo_path, INDEX_DIR_NAME)
    os.makedirs(idx_dir, exist_ok=True)
    index_path = os.path.join(idx_dir, "index.faiss")
    meta_path = os.path.join(idx_dir, "meta.json")
    faiss.write_index(index, index_path)
    with open(meta_path, "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)



def load_index(repo_path: str):
    from .config import INDEX_DIR_NAME
    idx_dir = os.path.join(repo_path, INDEX_DIR_NAME)
    index_path = os.path.join(idx_dir, "index.faiss")
    meta_path = os.path.join(idx_dir, "meta.json")
    if not os.path.exists(index_path) or not os.path.exists(meta_path):
        raise FileNotFoundError("Index not found; run `ghostwriter index` first.")
    index = faiss.read_index(index_path)
    with open(meta_path, "r", encoding="utf-8") as f:
        meta = json.load(f)
    return index, meta
