## 2024-05-24 - String-based Path Traversal Bypass
**Vulnerability:** String-based `startswith()` checks in Python (e.g. `file_path.startswith(CACHE_DIR)`) for path traversal prevention are vulnerable to bypass if an attacker uses a directory named `cache_bypass` because `/app/cache_bypass/` technically starts with the string `/app/cache`.
**Learning:** `os.path.commonpath()` or appending `os.sep` to the base directory before the check is the proper way to prevent directory traversal bypass when using string comparison.
**Prevention:** Always use `os.path.commonpath([base_dir, target_path]) == base_dir` or ensure `os.sep` is appended to the `base_dir` when performing string-based path containment checks.
