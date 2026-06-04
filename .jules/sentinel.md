
## 2024-05-24 - Path Traversal Bypass via startswith()
**Vulnerability:** Checking if a path is inside a directory using `path.startswith(base_dir)` can be bypassed if an attacker accesses a directory with the same prefix (e.g., `/cache_bypass` matches `/cache`).
**Learning:** String-based prefix matching for file paths is flawed without accounting for path separators.
**Prevention:** Use `os.path.commonpath([base_dir, target_path]) == base_dir` or ensure `os.sep` is appended to the base directory before using `startswith()`.
