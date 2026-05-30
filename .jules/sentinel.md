
## 2024-05-18 - Path Traversal bypass via startswith
**Vulnerability:** String-based path validation using `.startswith(base_dir)` is vulnerable to partial directory name bypass (e.g., matching `/app/cachebypass` against `/app/cache`).
**Learning:** Always use path-aware validation functions like `os.path.commonpath` rather than simple string prefix matching when verifying paths.
**Prevention:** Use `os.path.commonpath([base_dir, target_path]) == base_dir` to ensure the resolved path stays within the intended directory.
