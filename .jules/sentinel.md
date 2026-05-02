## 2024-05-18 - Path Traversal bypass via startswith
**Vulnerability:** Path traversal possible because `os.path.abspath(CACHE_DIR)` doesn't have trailing slash, and `.startswith()` allows partial directory matches (e.g. `/cache` matching `/cache_bypass`).
**Learning:** Using `startswith` for path boundary checks without a trailing slash is insecure.
**Prevention:** Use `os.path.commonpath([base_dir, target_path]) == base_dir` for path bound checks.
