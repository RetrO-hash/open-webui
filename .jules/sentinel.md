## 2024-05-18 - Path Traversal Vulnerability via string matching bypass
**Vulnerability:** Checking paths with `startswith()` allows partial directory matches (e.g. `startswith('/app/data/cache')` is True for `/app/data/cache_bypass/secret.txt`), allowing path traversal out of the intended directory.
**Learning:** String-based matching for paths is insufficient and insecure because it ignores directory boundaries.
**Prevention:** Always use `os.path.commonpath([base_dir, target_dir]) == base_dir` (or append `os.sep` to `base_dir`) when enforcing directory containment.
