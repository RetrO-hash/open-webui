## 2025-02-14 - [Path Traversal bypass via `startswith()`]
**Vulnerability:** The codebase relied on string prefix checks (`str.startswith()`) to enforce boundary isolation on file paths.
**Learning:** Checking if a path starts with a directory path string (e.g., `file_path.startswith('/app/cache')`) is vulnerable to partial directory matching. An attacker could construct a directory like `/app/cache_bypassed` which would successfully pass the `startswith` validation despite being completely outside the intended `/app/cache/` boundary.
**Prevention:** Always validate path traversal restrictions by comparing normalized, real file paths using structural constraints like `os.path.commonpath([base_dir, target_path]) == base_dir` rather than simple string prefix checks.
