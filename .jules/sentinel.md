## 2024-05-30 - Insecure path traversal checking using string `startswith`
**Vulnerability:** Checking directory constraints with `.startswith()` (e.g. `file_path.startswith(os.path.abspath(CACHE_DIR))`) allows partial directory name bypassing, such as `CACHE_DIR_bypass` matching `CACHE_DIR`.
**Learning:** Python's string prefix checking doesn't respect path component boundaries (like slashes). Therefore `/cache_bypass` matches `/cache`.
**Prevention:** Use `os.path.commonpath([base_dir, file_path]) == base_dir` to safely verify that `file_path` resides strictly within the `base_dir` component tree.
