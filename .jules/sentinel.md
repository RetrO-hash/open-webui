## 2025-02-23 - [Critical] Path Traversal via string startswith match
**Vulnerability:** String-based path checks like `file_path.startswith(os.path.abspath(CACHE_DIR))` are vulnerable to partial directory match path traversal (e.g., matching `/cache_bypass` against `/cache`).
**Learning:** `startswith` checks on directory paths can be bypassed if the directory string does not include a trailing slash, allowing an attacker to access a sibling directory that shares the same prefix.
**Prevention:** Use `os.path.commonpath([base_dir, target_path]) == base_dir` or ensure that `os.sep` is appended to the base directory before using `startswith`.
