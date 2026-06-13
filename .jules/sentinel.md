## 2024-05-16 - Fix Path Traversal Bypass Vulnerability

**Vulnerability:** String-based `startswith()` checks for directory path traversal prevention are vulnerable to partial directory name bypasses (e.g., matching `/cache_bypass` against `/cache`).
**Learning:** Using `startswith()` allows attackers to access files outside the intended directory if they create a sibling directory with a name that extends the original directory name.
**Prevention:** The most robust solution is to use `os.path.commonpath([base_dir, target_path]) == base_dir`, or ensure `os.sep` is appended to the base directory path before checking.
