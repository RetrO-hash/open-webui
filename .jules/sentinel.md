## 2024-05-24 - Partial Directory Path Traversal Bypass
**Vulnerability:** Path traversal checks using `startswith()` without trailing slashes are vulnerable to partial directory name bypasses (e.g., `/app/cache_bypass` bypassing the check for `/app/cache`).
**Learning:** `startswith()` is insecure for validating path prefixes because it matches substrings instead of entire directory path components.
**Prevention:** Use `os.path.commonpath([base_dir, target_path]) == base_dir` or ensure `os.sep` is appended to the base directory path before checking.
