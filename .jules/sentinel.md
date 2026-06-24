## 2024-05-30 - [Path Traversal Bypass via startswith]
**Vulnerability:** A path traversal vulnerability existed in the file download and transcription logic due to the use of string-based `startswith()` for directory restriction (e.g. `/cache`). This allowed access to sibling directories like `/cache_bypass`.
**Learning:** The `startswith()` string method is insufficient for path traversal prevention because it can match partial directory names.
**Prevention:** Always use `os.path.commonpath([base_dir, target_path]) == base_dir` after resolving all paths with `os.path.abspath` or `os.path.realpath` to accurately determine directory inclusion.
