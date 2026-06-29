## 2024-05-18 - Path Traversal Bypass via startswith
**Vulnerability:** Path traversal mitigations using `startswith()` on path strings are vulnerable to partial directory name bypasses (e.g., a path to `/tmp/cache_bypass` passes a `.startswith('/tmp/cache')` check).
**Learning:** `startswith()` only checks string prefixes without respecting directory boundaries, allowing attackers to access sibling directories sharing the same prefix.
**Prevention:** Always use `os.path.commonpath([base_dir, target_path]) == base_dir` or ensure paths have a trailing `os.sep` before comparison to strictly enforce directory boundaries.
