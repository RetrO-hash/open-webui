## 2024-05-30 - Path Traversal Vulnerability Bypass
**Vulnerability:** Path traversal check using `startswith()` string matching instead of correct path resolution logic.
**Learning:** Checking if an absolute path string starts with a base directory string (e.g. `file_path.startswith(CACHE_DIR)`) can be bypassed by naming a sibling directory with a prefix of the base directory (e.g., base is `/app/data/cache` and requested path resolves to `/app/data/cache_bypass/secret.txt`).
**Prevention:** Always use `os.path.commonpath([base_dir, file_path]) == base_dir` or ensure a trailing slash `os.sep` is appended to the base directory before using `startswith()`.
