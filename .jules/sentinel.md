## 2024-05-24 - Path Traversal Bypass via startswith()

**Vulnerability:** Path traversal checks using string prefix matching `startswith()` allows bypasses (e.g., `CACHE_DIR_bypass` matches `CACHE_DIR`).
**Learning:** String-based prefix matching is an insecure way to validate whether a path is safely contained within another directory.
**Prevention:** Use `os.path.commonpath([base_dir, target_path]) == base_dir` or ensure paths end with a trailing separator to prevent partial directory name bypasses.
