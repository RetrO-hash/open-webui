## 2024-05-24 - Path Traversal bypass with startswith
**Vulnerability:** Path traversal checks using `startswith()` on directory paths are vulnerable to partial directory name bypasses (e.g., `cache_bypass` matches `cache`).
**Learning:** `os.path.commonpath([base_dir, target_path]) == base_dir` is the robust way to check if a file is within a directory.
**Prevention:** Avoid `startswith()` for path inclusion checks. Use `os.path.commonpath` with absolute paths.
