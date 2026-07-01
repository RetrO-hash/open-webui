## 2024-05-15 - Partial Directory Name Match Bypass (Path Traversal to RCE)
**Vulnerability:** A path traversal mitigation using `startswith()` (e.g. `file_path.startswith(base_dir)`) allowed bypassing the check using paths with partial directory name matches (e.g. `base_dir_bypass/file`), leading to Arbitrary File Write which is a common vector for RCE by overwriting application source or config files.
**Learning:** `startswith()` only checks string prefixes without respecting directory boundaries (`/`), allowing a path like `/app/cache_bypass/secret` to pass a check for `/app/cache`.
**Prevention:** Always use `os.path.commonpath([base_dir, target_path]) == base_dir` after converting both to absolute paths, or explicitly append `os.sep` to the `base_dir` before checking `startswith()`.
