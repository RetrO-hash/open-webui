## 2024-05-24 - [Path Traversal bypass via startswith()]
**Vulnerability:** Using `startswith()` to check if a resolved file path is within a base directory can be bypassed if an attacker controls a partial directory name matching the base directory (e.g., matching `/cache_bypass` against base directory `/cache`).
**Learning:** `startswith()` only checks string prefixes. A path like `/cache_bypass/secret.txt` starts with `/cache`, passing the check but escaping the intended `/cache/` base directory.
**Prevention:** Use `os.path.commonpath([base_dir, target_path]) == base_dir` to safely verify that a resolved target path is strictly contained within the base directory path, as it correctly handles path components rather than just string prefixes.
