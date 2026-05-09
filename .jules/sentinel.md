## 2024-05-24 - Fix partial directory bypass via startswith

**Vulnerability:** Path traversal check bypassed using `startswith` string matching.
**Learning:** `os.path.abspath(path).startswith(base_dir)` matches prefix strings. If `base_dir` is `/tmp/cache`, an attacker path `/tmp/cache_bypass/file` would bypass the check.
**Prevention:** Use `os.path.commonpath([base_dir, target_path]) == base_dir` to ensure directory hierarchy matches securely.
