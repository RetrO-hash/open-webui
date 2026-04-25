## 2025-02-18 - Path Traversal bypass with startswith()
**Vulnerability:** Path traversal vulnerabilities were found in `/cache/{path:path}` and `/transcriptions` endpoints where `startswith()` was used to validate directory paths (e.g. `file_path.startswith(os.path.abspath(CACHE_DIR))`).
**Learning:** Using `startswith()` for directory validation is insecure. If `CACHE_DIR` is `/cache`, a requested path of `/cache_bypass/secrets.txt` will pass the `startswith()` check because the string `/cache_bypass` starts with `/cache`, allowing directory traversal.
**Prevention:** Use `os.path.commonpath([base_dir, target_path]) == base_dir` to properly validate that a target file path remains within the intended base directory.
