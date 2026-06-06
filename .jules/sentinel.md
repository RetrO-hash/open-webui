
## 2024-05-24 - Path Traversal via `.startswith()` bypass
**Vulnerability:** Path traversal using weak `.startswith()` checks.
**Learning:** Using `file_path.startswith(os.path.abspath(CACHE_DIR))` is vulnerable to partial directory name bypass (e.g., matching `/cache_bypass` against `/cache`).
**Prevention:** Always use `os.path.commonpath([base_dir, target_path]) == base_dir` or ensure `os.sep` is appended to the base directory path when validating paths in Python.
