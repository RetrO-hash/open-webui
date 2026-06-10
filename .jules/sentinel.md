
## 2024-05-24 - [Path Traversal bypass using startswith]
**Vulnerability:** Path traversal checks that rely on `startswith` string matching can be bypassed. For example, `/app/data/cache_bypass` starts with `/app/data/cache`.
**Learning:** Using string manipulation methods like `startswith` to secure file paths is inherently flawed because they don't account for directory boundaries (e.g. `/`).
**Prevention:** Always use `os.path.commonpath([base_dir, target_path]) == base_dir` combined with `os.path.abspath` or `os.path.realpath` to properly enforce path isolation constraints.
