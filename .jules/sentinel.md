## 2024-05-18 - Path Traversal Bypass via startswith()
**Vulnerability:** A path traversal bypass was discovered in endpoints verifying file paths using `str.startswith()` (e.g., `/cache/{path}`).
**Learning:** `startswith()` is a naive string comparison. When verifying a directory like `/app/cache`, an attacker can request `/app/cache_bypass/secret.txt`. The absolute path `/app/cache_bypass/secret.txt` technically starts with the string `/app/cache`, bypassing the security check while pointing to an entirely different, sibling directory.
**Prevention:** Always use `os.path.commonpath([base_dir, target_path]) == base_dir` to ensure the target path strictly resides within the directory hierarchy, securely comparing path components rather than just string prefixes.
