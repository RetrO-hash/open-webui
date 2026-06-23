
## 2024-05-24 - Fix partial directory name bypass in path traversal prevention
**Vulnerability:** Path traversal prevention used a string-based `startswith()` check (`file_path.startswith(base_dir)`), which allowed a bypass if an attacker used a directory name starting with the base directory's name (e.g., `cache_bypass` matching `cache`).
**Learning:** When using `startswith()` for path checking, partial matches can allow bypassing intended restrictions.
**Prevention:** Always use `os.path.commonpath([base_dir, target_path]) == base_dir` when checking if a path resides within a specific directory.
