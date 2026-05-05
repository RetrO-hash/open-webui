
## 2024-05-24 - Path Traversal Bypass via `startswith()`
**Vulnerability:** Path traversal defenses used `path.startswith(base_dir)` to ensure files stayed within allowed directories, which is vulnerable to partial directory matching (e.g., matching `/app/data/cache_bypass` against `/app/data/cache`).
**Learning:** String-based `startswith()` checks are vulnerable to partial directory name bypasses in Python.
**Prevention:** The most robust solution is to use `os.path.commonpath([base_dir, target_path]) == base_dir` to ensure the path securely resides inside the intended directory.
