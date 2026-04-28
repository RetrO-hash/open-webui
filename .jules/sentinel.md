## 2024-05-18 - Path Traversal bypass via startswith()
**Vulnerability:** Path traversal checks in `main.py` and `audio.py` used `file_path.startswith(CACHE_DIR)`, which is vulnerable to partial directory name bypass (e.g. `../cache_bypass/` matches `/app/cache`).
**Learning:** `startswith()` is insecure for validating directory paths as it matches text prefixes instead of structural path elements.
**Prevention:** Always use `os.path.commonpath([base_dir, target_path]) == base_dir` or append `os.sep` to `base_dir` before matching to ensure robust directory restriction.
