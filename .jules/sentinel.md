## 2024-05-24 - Partial Path Traversal Bypass
**Vulnerability:** Path traversal prevention checks using `startswith` on file paths are vulnerable to partial directory name bypasses (e.g., matching `/cache_bypass` against `/cache`).
**Learning:** `startswith` checks strings, not path components.
**Prevention:** Use `os.path.commonpath([base_dir, target_path]) == base_dir` or append `os.sep` to the base directory path before checking `startswith`.
