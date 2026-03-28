
## 2024-03-28 - Incomplete Path Traversal Prevention
**Vulnerability:** A path traversal check using `startswith()` without appending `os.sep` allows access to directories with the same prefix as the target directory (e.g., matching `/cache_bypass` against `/cache`).
**Learning:** Checking if a resolved path starts with another resolved path is insecure unless the base path includes a trailing separator. Otherwise, an attacker can create a sibling directory that shares the prefix and bypass the check.
**Prevention:** Always append `os.sep` (or `/` if using strings and depending on the OS) to the base directory path before performing a string-based `startswith()` check to prevent traversal, or use robust path resolution functions like `os.path.commonpath`.
