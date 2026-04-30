## 2024-10-24 - [CRITICAL] Fix Path Traversal via Partial Match Byapss
**Vulnerability:** Path traversal in `backend/open_webui/main.py`'s `/cache/{path}` endpoint and `backend/open_webui/routers/audio.py`'s file upload. The vulnerability uses `file_path.startswith(os.path.abspath(CACHE_DIR))` which allows bypassing by suffixing the directory name (e.g., `CACHE_DIR` + `_bypass`).
**Learning:** `startswith()` string matching for paths is insufficient and allows accessing unintended directories with the same prefix.
**Prevention:** Use `os.path.commonpath([base_dir, file_path]) == base_dir` or append `os.sep` to the `base_dir` before string-based prefix checking.
