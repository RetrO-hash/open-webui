
## 2024-05-24 - Path Traversal Bypass via startswith()
**Vulnerability:** Path traversal filter bypass where `os.path.abspath(path).startswith(os.path.abspath(base_dir))` is used to prevent escaping a directory.
**Learning:** String-based `startswith()` matching is insufficient for path boundary validation. If `base_dir` is `/data/cache`, a requested path traversing to `/data/cache_bypass/file.txt` will result in the string `/data/cache_bypass/file.txt`, which perfectly starts with the string `/data/cache`, bypassing the filter.
**Prevention:** Use `os.path.commonpath([base_dir_abs, file_path_abs]) == base_dir_abs` or verify that the prefix includes a trailing directory separator `os.sep` to enforce exact directory bounds.
