## 2024-05-24 - Python Path Traversal Bypass via startswith()
**Vulnerability:** Path traversal checks using `path.startswith(base_dir)` are vulnerable to bypasses when `base_dir` does not have a trailing slash. E.g., `startswith('/cache')` can be bypassed with `/cache_bypass`.
**Learning:** String prefix checks are insufficient for path traversal prevention.
**Prevention:** Always use `os.path.commonpath([base_dir, target_path]) == base_dir` or ensure `os.sep` is appended to the base directory path.
