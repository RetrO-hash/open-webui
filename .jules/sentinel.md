
## 2024-05-18 - Path Traversal bypass with startswith()
**Vulnerability:** Path traversal check bypassing using `startswith()` on path strings.
**Learning:** Checking directory traversal by using `path.startswith(base_dir)` is vulnerable if `base_dir` doesn't end with a slash, e.g., `/cache_bypass` matches `/cache`.
**Prevention:** Use `os.path.commonpath([path, base_dir]) == base_dir` or ensure paths have trailing slashes.
