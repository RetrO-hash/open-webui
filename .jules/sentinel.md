## 2024-05-18 - [Path Traversal in Python]
**Vulnerability:** String-based `startswith()` checks on paths are vulnerable to partial directory name bypasses (e.g., matching `/cache_bypass` against `/cache`).
**Learning:** This is an Arbitrary File Write vulnerability acting as an RCE vector. When files are created, it can write outside intended paths leading to code execution via overwritting application files.
**Prevention:** Use `os.path.commonpath([base_dir, target_path]) == base_dir` or ensure `os.sep` is appended to the base directory path before checking.
