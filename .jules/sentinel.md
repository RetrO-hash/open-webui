
## 2025-02-27 - Directory Path Traversal Prevention bypass via string startswith()
**Vulnerability:** Checking directory constraints with string methods (`file_path.startswith(base_dir)`) allows bypassing the constraint if the target directory merely shares a prefix (e.g., matching `/app/cache_bypass/secrets.txt` against `/app/cache`).
**Learning:** `startswith()` on absolute file paths does not account for directory separators, so it incorrectly permits paths that share the same string prefix but branch into a completely different directory.
**Prevention:** Use `os.path.commonpath([base_dir, target_path]) == base_dir` (or ensure `base_dir` ends with `os.sep` before checking) to guarantee the resolved target path strictly resides within the directory tree of the base path.
