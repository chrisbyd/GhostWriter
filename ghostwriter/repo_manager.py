
# ghostwriter/repo_manager.py

import os
from git import Repo

def ensure_repo(repo_url_or_path: str) -> str:
    """
    如果 repo_url_or_path 是 URL，则 clone 或 pull；
    否则视为本地路径，检查存在性。
    返回本地路径。
    """
    if repo_url_or_path.startswith("http://") or repo_url_or_path.startswith("https://") or repo_url_or_path.endswith(".git"):
        name = os.path.basename(repo_url_or_path).replace(".git", "")
        local_dir = os.path.join("repos", name)
        if os.path.exists(local_dir):
            try:
                repo = Repo(local_dir)
                repo.remotes.origin.pull()
            except Exception as e:
                print(f"⚠️ Pull failed, recloning: {e}")
                # 重新 clone
                Repo.clone_from(repo_url_or_path, local_dir)
        else:
            Repo.clone_from(repo_url_or_path, local_dir)
        return local_dir
    else:
        if not os.path.isdir(repo_url_or_path):
            raise FileNotFoundError(f"Path {repo_url_or_path} does not exist.")
        return repo_url_or_path
