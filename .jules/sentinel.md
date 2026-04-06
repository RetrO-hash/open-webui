## 2024-05-18 - String-Based Path Traversal Bypass
**Vulnerability:** Path traversal checks using `.startswith()` on file paths (e.g., `file_path.startswith(cache_dir)`) are vulnerable to partial directory name matches. If `cache_dir` is `/data/cache`, a payload accessing `/data/cache_bypass/file.txt` will pass the `.startswith()` check.
**Learning:** String prefix matching is insufficient for verifying directory containment.
**Prevention:** Use `os.path.commonpath([base_dir, target_path]) == base_dir` to ensure the target path is strictly contained within the base directory.
