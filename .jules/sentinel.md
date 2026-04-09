## 2024-05-18 - Path Traversal via Partial Directory Name Bypass
**Vulnerability:** The application used `path.startswith(base_dir)` to prevent path traversal when serving cached files and saving audio transcriptions.
**Learning:** `startswith()` is insecure for path validation because an attacker can supply a path like `/app/cache_bypass/secret.txt`, which successfully starts with `/app/cache`, allowing them to escape the intended directory boundary if they can control folder names at the root level.
**Prevention:** Always use robust path resolution and comparison logic. `os.path.commonpath([base_dir, target_path]) == base_dir` is the safest way in Python to ensure a resolved path is strictly within a specific base directory.
