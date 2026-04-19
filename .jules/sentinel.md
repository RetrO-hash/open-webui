## 2024-05-15 - Partial Directory Match Path Traversal
**Vulnerability:** Path traversal in the `/cache/{path}` endpoint via partial directory name matching. `file_path.startswith(os.path.abspath(CACHE_DIR))` allowed bypassing the check using paths like `../cache_bypassed/secret.txt`.
**Learning:** Python's string `startswith()` method does not check for directory boundaries (e.g. `/cache` vs `/cache_bypass`), making it unsafe for validating if a file path is contained within a specific directory.
**Prevention:** Use `os.path.commonpath([base_dir, target_path]) == base_dir` to ensure the target path is strictly within the intended base directory.
