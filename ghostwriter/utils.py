# ghostwriter/utils.py

import os

def list_code_files(repo_path: str, exts=None):
    if exts is None:
        exts = [".py", ".js", ".ts", ".java", ".go"]
    files = []
    for root, dirs, fs in os.walk(repo_path):
        # 跳过 .git 目录和索引文件夹
        if ".git" in root or "ghost_index" in root:
            continue
        for f in fs:
            if os.path.splitext(f)[1] in exts:
                files.append(os.path.join(root, f))
    return files

def read_file_chunks(file_path: str, chunk_size: int = 200, stride: int = 100):
    """
    分 chunk + metadata 返回 (text, metadata) 列表
    metadata 包括 file path, start_line, end_line
    """
    chunks = []
    try:
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            lines = f.read().splitlines()
    except Exception:
        return []
    n = len(lines)
    for i in range(0, n, stride):
        piece = lines[i : i + chunk_size]
        if not piece:
            break
        chunk_text = "\n".join(piece)
        metadata = {
            "file": file_path,
            "start_line": i,
            "end_line": i + len(piece),
        }
        chunks.append((chunk_text, metadata))
        if i + chunk_size >= n:
            break
    return chunks

def format_diff(diff_text: str) -> str:
    """
    对 diff 文本做简单清理 / 高亮处理（可扩展）
    """
    return diff_text

