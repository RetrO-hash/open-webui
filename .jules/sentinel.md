## 2024-05-16 - Path validation logic via partial matching
**Vulnerability:** Path validation checks using `str.startswith()` can be bypassed if a user uses a directory name that partially matches the base directory. This is an Arbitrary File Write/Read vulnerability, which can act as a primary vector for achieving Remote Code Execution (RCE) by overwriting application source files or configurations.
**Learning:** String prefix matching is insufficient for path boundary enforcement because it does not respect path separators.
**Prevention:** Always use `os.path.commonpath([base_dir, target_path]) == base_dir` or append `os.sep` to the base directory path before checking.
