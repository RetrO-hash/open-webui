## 2024-05-24 - [Path Traversal bypass via startswith()]
**Vulnerability:** String-based `startswith()` checks against paths allow partial path bypasses (e.g., matching `/app/data/cache_bypass` against `/app/data/cache`).
**Learning:** Using `startswith()` for path containment checks is insecure.
**Prevention:** Use `os.path.commonpath([base_dir, target_path]) == base_dir` or append `os.sep` to the base directory path before checking.
