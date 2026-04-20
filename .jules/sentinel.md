
## 2024-05-24 - Path Traversal bypass with startswith()
**Vulnerability:** Path traversal checks in `backend/open_webui/main.py:serve_cache_file` and `backend/open_webui/routers/audio.py:transcription` used string comparison (`startswith()`) on `os.path.abspath`/`os.path.realpath` results. This is vulnerable to partial directory name bypasses (e.g., verifying `file_path.startswith('/cache')` could be bypassed by a path resolving to `/cache_bypass/file.txt`).
**Learning:** `startswith()` on path strings is not a secure way to prevent path traversals because it doesn't respect path segment boundaries (the `/` separator).
**Prevention:** Use `os.path.commonpath([base_dir, target_path]) == base_dir` or ensure that the base directory path ends with a separator (`os.sep`) before using `startswith()`. The `os.path.commonpath` approach is generally more robust.
