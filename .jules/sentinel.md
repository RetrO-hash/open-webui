## 2024-05-30 - [Path Traversal bypass with startswith]
**Vulnerability:** String-based `startswith()` checks on directory paths can be bypassed by using a target directory name that shares the same prefix as the base directory (e.g., `/app/cache_bypass` bypasses `/app/cache`).
**Learning:** Checking if an absolute path starts with a base directory string is insufficient for path traversal prevention.
**Prevention:** Always use `os.path.commonpath([base_dir, target_path]) == base_dir` or ensure `os.sep` is appended to the base directory path before checking.
