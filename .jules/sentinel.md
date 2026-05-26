## 2024-05-18 - [Path Traversal bypass via startswith()]
**Vulnerability:** Usage of `str.startswith()` to validate paths against a base directory allows for partial path name bypasses (e.g. `/app/cache_bypass` bypasses a check against `/app/cache`).
**Learning:** Checking directory bounds using string prefix checks is fundamentally insecure and susceptible to bypasses, especially on paths without trailing slashes.
**Prevention:** Use `os.path.commonpath([base_dir, target_path]) == base_dir` (with absolute or real paths) instead of `.startswith()`.
