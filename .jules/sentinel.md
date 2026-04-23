## 2024-10-24 - [Path Traversal bypass due to startswith()]
**Vulnerability:** String `startswith()` used for directory traversal checks allows bypasses where a malicious path starts with the base path string but doesn't actually reside in the base directory (e.g. `/app/cache_bypass` passes `startswith('/app/cache')`).
**Learning:** Checking directory constraints simply using `path.startswith(base_dir)` is inherently flawed because paths are hierarchical, not flat strings. Wait, there's another point.
**Prevention:** Always use `os.path.commonpath([base_dir, target_path]) == base_dir` or append `os.sep` to `base_dir` before string comparisons.
