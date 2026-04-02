
## 2024-05-18 - Path Traversal Bypass via `startswith()` Without Trailing Separator
**Vulnerability:** A path traversal vulnerability existed where input paths were checked against a base directory using `.startswith()` without appending a trailing directory separator (`os.sep`) to the base directory path string.
**Learning:** Checking `/path/to/cache_bypass/secret`.startswith(`/path/to/cache`) returns `True`. This string-matching approach fails to validate that the resolved directory matches the intended base directory.
**Prevention:** Always use `os.path.commonpath([base_dir, target_path]) == base_dir` or ensure that `startswith()` validations append a trailing separator (e.g., `base_dir + os.sep`) to prevent partial directory name matches.
