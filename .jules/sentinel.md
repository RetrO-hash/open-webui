## 2024-05-18 - Path Traversal Vulnerability via `startswith` path checks
**Vulnerability:** Path traversal in static file serving (`serve_cache_file`) and file uploads (`transcription`) due to `startswith` directory matching. An attacker could access or write to files in sibling directories (e.g., `/cache_bypass` starting with `/cache`).
**Learning:** `startswith()` only checks character sequences, failing to differentiate directory segments (`/cache_bypass/passwd` starts with `/cache`).
**Prevention:** Use `os.path.commonpath([base_dir, target_path]) == base_dir` for proper segment-by-segment path validation.
