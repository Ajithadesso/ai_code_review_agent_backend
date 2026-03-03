from app.registry import register_tool
import os

@register_tool("collect_repo_summary")
def collect_repo_summary(path: str):
    """
    Produces a lightweight structural summary of the repo:
    - file tree (trimmed)
    - approximate size per directory
    - key entrypoints
    """

    file_tree = []
    dir_sizes = {}
    entrypoints = []

    max_files = 500  # to avoid huge monorepos

    for root, _, files in os.walk(path):
        rel_root = os.path.relpath(root, path)
        for f in files:
            if len(file_tree) >= max_files:
                break

            full_path = os.path.join(root, f)
            rel_path = os.path.relpath(full_path, path)
            try:
                size = os.path.getsize(full_path)
            except OSError:
                size = 0

            file_tree.append({
                "path": rel_path,
                "size": size
            })

            # accumulate per directory
            dir_sizes[rel_root] = dir_sizes.get(rel_root, 0) + size

            # simple heuristic for entrypoints
            lower = f.lower()
            if any(lower.startswith(prefix) for prefix in ["main", "app", "server", "index"]):
                entrypoints.append(rel_path)

    # sort directory sizes descending
    dir_sizes_sorted = sorted(
        [{"path": k, "size": v} for k, v in dir_sizes.items()],
        key=lambda x: x["size"],
        reverse=True
    )

    return {
        "file_count": len(file_tree),
        "files": file_tree,
        "dirs_by_size": dir_sizes_sorted,
        "entrypoints": entrypoints[:20]
    }
