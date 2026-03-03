import os
import shutil
import uuid
from git import Repo

TEMP_BASE = "tmp_repos"
os.makedirs(TEMP_BASE, exist_ok=True)

def clone_repo(repo_url: str) -> str:
    folder_name = str(uuid.uuid4())
    clone_path = os.path.join(TEMP_BASE, folder_name)
    Repo.clone_from(repo_url, clone_path)
    return clone_path

def cleanup_repo(path: str):
    if os.path.exists(path):
        shutil.rmtree(path)
