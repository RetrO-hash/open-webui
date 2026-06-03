## 2025-02-18 - Path Traversal startswith Bypass
**Vulnerability:** Path traversal defenses in `main.py` and `audio.py` used `startswith` string matching on absolute paths without enforcing a trailing directory separator. This allowed bypassing checks if an attacker referenced a directory that shared the same name prefix as the restricted directory (e.g., `/cache_bypass` starting with `/cache`).
**Learning:** String prefix checks on paths are inherently flawed due to potential sibling directory prefix overlap. Even when combined with `abspath` or `realpath`, `startswith` alone does not validate the logical directory boundary.
**Prevention:** Use `os.path.commonpath` to ensure the normalized target path is strictly contained within the normalized base directory boundary.
