## 2025-02-14 - [Path Traversal bypass in startswith]
**Vulnerability:** Path traversal bypass in cache and audio API due to `startswith()` string matching without a trailing slash (`os.sep`).
**Learning:** Checking `path.startswith("/app/cache")` incorrectly allows access to `/app/cache_bypass/` because it's a string prefix match, not a directory boundary check.
**Prevention:** Always append `os.sep` to the base directory before performing a `startswith()` check to ensure the target path strictly resides inside the intended directory boundary.
