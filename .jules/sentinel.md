## 2025-01-20 - Partial Directory Path Traversal Bypass using startswith()
**Vulnerability:** Python's `str.startswith()` used for path traversal prevention allows partial directory name bypasses. E.g., `startswith('/app/cache')` matches an attacker-controlled directory `/app/cache_bypass`.
**Learning:** Using purely string-based matching for file system structures misses OS path segment boundaries unless a trailing slash `os.sep` is strictly enforced.
**Prevention:** Use `os.path.commonpath([base_dir, target_path]) == base_dir` after converting all inputs to absolute paths (`os.path.abspath` or `os.path.realpath`) to strictly evaluate paths based on logical path segments rather than strings.
