## 2024-11-20 - Fix Path Traversal Bypass using startswith

**Vulnerability:** The application was using `file_path.startswith(os.path.abspath(CACHE_DIR))` to prevent path traversal in `backend/open_webui/main.py` and `backend/open_webui/routers/audio.py`.
**Learning:** Using `startswith()` for path traversal checks is vulnerable to partial directory matching. For example, if `CACHE_DIR` is `/app/data/cache`, an attacker can access files in `/app/data/cache_bypass` because `/app/data/cache_bypass/secret.txt`.startswith(`/app/data/cache`) is True.
**Prevention:** Always use `os.path.commonpath([base_dir_abs, file_path_abs]) == base_dir_abs` or ensure `os.sep` is appended to the base directory path before checking.
