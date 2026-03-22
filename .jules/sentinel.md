## 2024-05-18 - Path Traversal Bypass using string `startswith()`
**Vulnerability:** Path traversal checks in `backend/open_webui/routers/audio.py` and `backend/open_webui/main.py` relied on string-based `startswith()` to prevent traversal outside of a target directory.
**Learning:** Checking if a path starts with another string (e.g. `"/cache"`) is not sufficient to prevent bypassing the directory boundary, because a directory named `"/cache_bypass"` will incorrectly match the `startswith()` condition.
**Prevention:** Always append `os.sep` to the target directory path when performing string-based prefix checks for path traversal mitigation (e.g., `path.startswith(base_dir + os.sep)`).
