## 2024-04-12 - Path Traversal Bypass in `startswith`
**Vulnerability:** String-based `startswith()` checks are vulnerable to partial directory name bypasses (e.g., matching '/cache_bypass' against '/cache').
**Learning:** Using `startswith` on file paths without trailing slashes allows unintended directory traversal if a directory with a matching prefix exists.
**Prevention:** Use `os.path.commonpath([base_dir, target_path]) == base_dir` for robust path traversal prevention.
