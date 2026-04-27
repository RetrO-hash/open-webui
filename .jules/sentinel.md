
## 2024-05-18 - [Path Traversal bypass using string `.startswith` check]
**Vulnerability:** Path traversal bypass in file serving and saving endpoints (`/cache/{path:path}` and audio transcriptions) where directories were validated using `os.path.realpath(target).startswith(os.path.realpath(base))`.
**Learning:** Checking if a path is inside a directory using string `startswith()` can be bypassed. For example, if the base directory is `/cache`, a path like `/cache_bypass/secret.txt` will pass the check because `/cache_bypass/secret.txt` starts with `/cache`.
**Prevention:** Use `os.path.commonpath([base_dir, target_path]) == base_dir` to properly validate path containment in Python, or ensure `os.sep` is appended to the base directory path before checking `startswith`.
