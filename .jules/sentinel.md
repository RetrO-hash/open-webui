## 2024-05-24 - Path Traversal bypass in startswith check
**Vulnerability:** Path traversal in file serving (`/cache/{path}`) and audio transcriptions due to `startswith` checks not appending `os.sep`. This allows bypassing checks by creating a directory or using a path that shares the prefix (e.g., `/tmp/cache_bypass/` starting with `/tmp/cache`).
**Learning:** Checking if a path is inside a directory using `startswith(directory_path)` allows attackers to escape the directory if they can control part of the string suffix, since partial path matches are evaluated as true.
**Prevention:** Always append `os.sep` to the base directory before using `startswith()` for path checking, or use a reliable tool like `pathlib.Path.is_relative_to()`.
