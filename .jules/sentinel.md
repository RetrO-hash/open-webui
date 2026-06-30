## 2024-05-24 - Path Traversal bypass via startswith()
**Vulnerability:** Arbitrary file read/write via path traversal. When checking if a path is inside a base directory using `file_path.startswith(base_dir)`, an attacker can bypass the check using a similarly named directory (e.g., `/app/cache2` starts with `/app/cache`). This path traversal is a vector for Remote Code Execution (RCE).
**Learning:** `startswith()` on path strings is insufficient for directory traversal prevention because it matches prefixes, not directory boundaries.
**Prevention:** Use `os.path.commonpath([os.path.abspath(base_dir), os.path.abspath(file_path)]) == os.path.abspath(base_dir)` to ensure the resolved file path strictly belongs to the intended base directory.
