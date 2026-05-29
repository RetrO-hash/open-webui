## 2024-05-24 - [CRITICAL] Partial-Match Path Traversal via string startswith
**Vulnerability:** String-based prefix matching `file_path.startswith(base_dir)` allows partial directory traversal bypasses (e.g. matching `/cache_bypass` against `/cache`).
**Learning:** Path validation must always check the absolute path resolution component by component, not just string prefixes, otherwise attackers can access identically-prefixed directories.
**Prevention:** Use `os.path.commonpath([base_dir, file_path]) == base_dir` or append a trailing `os.sep` to the base directory before string comparison.
