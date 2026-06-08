## 2025-02-18 - Path Traversal Bypass via `startswith`
**Vulnerability:** Path traversal defenses in `main.py` and `audio.py` used `path.startswith(base_dir)`. A partial directory name match (e.g., `/cache_bypass` starting with `/cache`) allowed bypass of the directory traversal prevention mechanism.
**Learning:** Checking directory bounds using `startswith()` is insecure because it doesn't account for path separators, meaning `/app/cache_bypass` matches `/app/cache`.
**Prevention:** Use `os.path.commonpath([base_dir, target_path]) == base_dir` to ensure the resolved target path is strictly inside the base directory, as it properly handles path segments and separators.
