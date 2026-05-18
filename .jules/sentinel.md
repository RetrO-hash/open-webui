## 2024-10-24 - Path Traversal Bypass via startswith()
**Vulnerability:** String-based `startswith()` checks for directory path traversal prevention are vulnerable to partial directory name bypasses (e.g., matching `/cache_bypass` against `/cache`).
**Learning:** Using `startswith()` allows attackers to access parallel directories that share the same prefix if the base path lacks a trailing slash.
**Prevention:** Use `os.path.commonpath([base_dir, target_path]) == base_dir` or `pathlib.Path(target_path).is_relative_to(base_dir)` for robust path containment checks.
