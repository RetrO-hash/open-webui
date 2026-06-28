
## 2025-02-23 - Directory Traversal Bypass via startswith()
**Vulnerability:** Path traversal checks using `.startswith()` on directory paths are vulnerable to bypassing by appending a suffix to the directory name (e.g., `/tmp/cache` is matched by `/tmp/cache_bypass/secret.txt`).
**Learning:** Using string matching like `.startswith()` for path validation without appending `os.sep` allows for arbitrary file access if a directory with the prefix name exists or can be created by the attacker.
**Prevention:** Use `os.path.commonpath([base_dir, target_path]) == base_dir` to safely verify that a path resides within a specific directory, ensuring both paths are absolute.
