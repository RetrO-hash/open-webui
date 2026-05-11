
## 2024-05-24 - [Path Traversal bypass via startswith()]
**Vulnerability:** Path traversal protection using `.startswith()` on directory paths is vulnerable if there is no trailing slash. A directory named `/app/cache_bypass/` will bypass a check for `/app/cache`.
**Learning:** String-based prefix matching for file paths is flawed and can be bypassed.
**Prevention:** Use `os.path.commonpath([base_dir, target_path]) == base_dir` or explicitly verify against `os.path.abspath` combined with `os.sep`.
