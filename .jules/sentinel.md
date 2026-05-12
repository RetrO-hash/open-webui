
## 2025-01-20 - [Incomplete Path Traversal Prevention]
**Vulnerability:** A path traversal vulnerability existed because `file_path.startswith(base_dir)` was used to prevent traversal. Since it is a string comparison, `/app/cache_bypass/secret.txt` starts with `/app/cache` but points to a completely different directory.
**Learning:** String-based `startswith()` checks are vulnerable to partial directory name bypasses. Always use path-aware functions.
**Prevention:** Use `os.path.commonpath([base_dir, target_path]) == base_dir` or append `os.sep` to the base directory path to ensure robust directory traversal prevention.
