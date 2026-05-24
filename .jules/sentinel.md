## 2024-05-18 - [Fix Path Traversal Bypass via startswith]
**Vulnerability:** String `startswith` used for path traversal prevention (e.g. `if path.startswith(base)`) can be bypassed by paths that start with the base folder name but are part of a longer folder name (e.g. `/app/cache_bypass`).
**Learning:** `os.path.commonpath` is a much more robust approach as it checks path components instead of pure strings.
**Prevention:** Use `os.path.commonpath([base_dir, target_path]) == base_dir` or append `os.sep` to the base directory path when preventing directory path traversal.
