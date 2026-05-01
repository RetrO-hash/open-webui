## 2024-05-18 - Path Traversal Bypass via `startswith()`
**Vulnerability:** Directory traversal bypass due to using `startswith()` on absolute paths, allowing matching against directories with similar prefixes (e.g. `/cache` vs `/cache_bypass`).
**Learning:** String-based path prefix matching in python using `startswith()` is insecure because `/cache_bypass`.startswith(`/cache`) is True.
**Prevention:** Always use `os.path.commonpath([base, target]) == base` or ensure `os.sep` is appended to the base directory path when validating containment.
