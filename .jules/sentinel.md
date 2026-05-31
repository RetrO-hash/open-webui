## 2025-05-31 - [Path Traversal in Path Validations]
**Vulnerability:** Path traversal bypass due to using string `startswith()` for path validation. For example, validating if `/app/cache_bypass/secret.txt` starts with `/app/cache` returns `True`, allowing unauthorized directory access.
**Learning:** `startswith()` performs a simple character-by-character string comparison. It is fundamentally unsafe for validating directory structures because it ignores directory boundaries.
**Prevention:** Use `os.path.commonpath([base_dir, target_path]) == base_dir` to safely compare actual path hierarchy and prevent partial directory name bypasses. Always convert paths to absolute paths (`os.path.abspath` or `os.path.realpath`) before comparison.
