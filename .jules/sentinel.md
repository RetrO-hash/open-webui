## 2025-02-17 - [Path Traversal bypass using startswith]
**Vulnerability:** Path traversal bypass when verifying the allowed directory.
**Learning:** Checking a file path using `startswith(directory)` without appending a path separator allows path traversal via directory names that share the same prefix as the allowed directory.
**Prevention:** Ensure the check explicitly verifies the path starts with `directory + os.sep`.
