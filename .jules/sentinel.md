
## 2024-05-24 - Path Traversal bypass via startswith()
**Vulnerability:** A directory traversal check was implemented using `startswith()` (e.g., `if not file_path.startswith(CACHE_DIR):`). This allows partial directory name matching, enabling attackers to bypass the check by using a sibling directory that shares the same prefix (e.g., `/app/cache_bypass/` starting with `/app/cache`).
**Learning:** The `startswith()` string method is inherently unsafe for validating if a resolved path resides inside a target directory because it does not understand path segment boundaries.
**Prevention:** Always use `os.path.commonpath([base_dir, target_path]) == base_dir` (ensuring both paths are absolute) or ensure `os.sep` is appended to the base directory before using `startswith()`.
