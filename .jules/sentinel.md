## 2024-05-24 - [Path Traversal bypass vulnerability in Cache and Audio APIs]
**Vulnerability:** Path traversal verification logic using `.startswith()` on file paths (e.g., `file_path.startswith(CACHE_DIR)`).
**Learning:** Using `.startswith()` is vulnerable to bypasses because it only matches string prefixes, not actual path structures. For example, if `CACHE_DIR` is `/app/cache`, a user could traverse to `/app/cache_bypass/../etc/passwd` because `/app/cache_bypass` starts with `/app/cache`.
**Prevention:** Use `os.path.commonpath([base_dir, target_path]) == base_dir` or append `os.sep` to ensure proper directory containment checks.
