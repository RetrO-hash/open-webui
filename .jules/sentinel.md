## 2024-05-24 - Path Traversal Bypass via startswith()
**Vulnerability:** Path traversal protection using `startswith()` string matching (e.g., `path.startswith(base_dir)`) is vulnerable to a partial directory name bypass (e.g., matching `/tmp/cache_bypass` against `/tmp/cache`).
**Learning:** Using string manipulation for path boundaries is unreliable, as it doesn't respect system path separation logic.
**Prevention:** Always use `os.path.commonpath([base_dir, target_path]) == base_dir` or ensure `os.sep` is explicitly appended to the base directory before using `startswith()`.
