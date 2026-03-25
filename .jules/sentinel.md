## 2024-05-24 - Path Traversal bypass via startswith()
**Vulnerability:** Path traversal vulnerabilities in `backend/open_webui/main.py` and `backend/open_webui/routers/audio.py` using `.startswith()` to validate directory prefix matches.
**Learning:** Using `file_path.startswith(cache_dir)` directly without appending `os.sep` to `cache_dir` allows attackers to bypass the check by creating a directory with the same prefix (e.g. `/app/cache_bypass/` will match `/app/cache`).
**Prevention:** Always append `os.sep` to the base directory path before checking `.startswith()`, or use secure alternatives like `os.path.commonpath()`.
