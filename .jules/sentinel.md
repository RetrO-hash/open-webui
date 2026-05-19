## 2024-05-15 - [CRITICAL] Path Traversal via startswith bypass
**Vulnerability:** Path traversal checks in `serve_cache_file` and audio transcriptions used `.startswith()` on file paths, which allows bypass by appending to the directory name (e.g. `/tmp/cache` is a prefix of `/tmp/cache_bypass/secret.txt`).
**Learning:** Checking directory constraints with string `.startswith()` on paths is inherently insecure and bypassable.
**Prevention:** Use `os.path.commonpath([base_dir, target_path]) == base_dir` or ensure the base path ends with `os.sep` before checking.
