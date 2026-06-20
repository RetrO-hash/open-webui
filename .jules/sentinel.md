## 2024-06-20 - Path Traversal bypass via startswith
**Vulnerability:** Path traversal defenses implemented using `startswith()` on directory paths (e.g., `path.startswith("/cache")`) are vulnerable to partial directory name bypass (e.g., accessing `/cache_bypass/secret.txt`).
**Learning:** Checking paths with `startswith()` does not correctly handle directory boundaries, leading to path traversal if an attacker controls the file path but the check only checks string prefixes.
**Prevention:** The most robust solution is to use `os.path.commonpath([base_dir, target_path]) == base_dir`, ensuring both `base_dir` and `target_path` are converted to absolute paths first.
