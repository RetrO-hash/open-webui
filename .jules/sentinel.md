## 2024-11-23 - Directory Traversal via startswith() checks

**Vulnerability:** Path validation checks used string-based `startswith()` instead of `os.path.commonpath`. Example: `if not file_path.startswith(CACHE_DIR):`
**Learning:** `startswith()` is vulnerable to partial directory name bypasses (e.g. comparing `/cache_bypass` to `/cache` returns `True`). This can lead to arbitrary file reads/writes if an attacker controls parts of the path string.
**Prevention:** Use `os.path.commonpath([base_dir, file_path]) == base_dir` or append `os.sep` (e.g., `/`) to the end of the base directory path before comparing with `startswith()`.
