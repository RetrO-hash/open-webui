## 2024-10-25 - [Path Traversal bypass via startswith]
**Vulnerability:** Path traversal check bypassed using `startswith` (e.g. matching `/cache_bypass` with `/cache`).
**Learning:** Checking if a realpath starts with another realpath string is vulnerable to partial directory name bypasses.
**Prevention:** The robust solution is to use `os.path.commonpath([base_dir, target_path]) == base_dir` or ensure `os.sep` is appended to the base directory path.
