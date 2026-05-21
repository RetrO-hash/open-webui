## 2024-05-24 - Fix path traversal bypass in static asset resolution

**Vulnerability:** Path traversal bypass due to vulnerable `.startswith()` usage when verifying file paths inside intended directories. An attacker could potentially supply a path resolving to a sibling directory sharing the same prefix (e.g., `/cache_bypass` bypassing `/cache`).
**Learning:** Checking directory prefixes with string operations like `.startswith()` is vulnerable to partial matches.
**Prevention:** Use `os.path.commonpath([base_dir, target_path]) == base_dir` or ensure that `os.sep` is appended to the base directory before using string-based `startswith()` checks.
