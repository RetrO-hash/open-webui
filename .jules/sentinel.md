## 2024-05-15 - Fix Path Traversal startswith() Bypass
**Vulnerability:** Path traversal protection using `startswith()` on file paths is vulnerable to bypasses when a directory with a matching prefix exists (e.g., matching `/app/cache2/` against `/app/cache/`). This can lead to Arbitrary File Read and Write, which is an RCE vector in Python environments when application files or settings can be overwritten.
**Learning:** `startswith()` only checks string prefixes and does not respect path boundaries (directory separators).
**Prevention:** Use `os.path.commonpath([base_dir, target_path]) == base_dir` after resolving paths with `os.path.abspath()` or `os.path.realpath()` to ensure the target is strictly within the base directory.
