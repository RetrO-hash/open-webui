
## 2024-11-20 - Path Traversal Bypass via startswith()
**Vulnerability:** The `/cache/{path:path}` endpoint verified that the requested path started with the cache directory path using `file_path.startswith(os.path.abspath(CACHE_DIR))`. This allowed an attacker to bypass the check by requesting a path like `../cache_bypass/` if `CACHE_DIR` was `/cache`, because `/cache_bypass/` starts with `/cache`.
**Learning:** String-based prefix matching on file paths is inherently insecure for path traversal protection.
**Prevention:** Always use `os.path.commonpath([base_dir, target_path]) == base_dir` or append `os.sep` to the base directory path before checking.
