## 2024-05-24 - Path Traversal using startswith bypass
**Vulnerability:** Path traversal defenses using `startswith()` on file paths can be bypassed if the user-controlled path shares a common string prefix but not a directory path boundary (e.g., matching `/cache_bypass` against `/cache`).
**Learning:** String comparisons like `startswith()` are insufficient for filesystem paths unless a trailing directory separator (`/`) is strictly enforced on the base path.
**Prevention:** Use `os.path.commonpath([base_dir, target_path]) == base_dir` to ensure the resolved target path is strictly within the allowed base directory tree.
