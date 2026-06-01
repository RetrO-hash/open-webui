## 2024-05-24 - [Fix Path Traversal Bypass in main.py cache endpoint]
**Vulnerability:** The cache endpoint used string-based `startswith()` to validate paths, allowing an attacker to bypass directory isolation using a matching prefix (e.g., `/cache_bypass` bypassing `/cache`).
**Learning:** Using `startswith()` is dangerous for path validation because it does not treat paths as a hierarchy of directories.
**Prevention:** Use `os.path.commonpath` to ensure strict separation and correct path resolution.
