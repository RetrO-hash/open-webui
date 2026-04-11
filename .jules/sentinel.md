## 2024-05-15 - [Path Traversal bypass due to startswith]

**Vulnerability:** Path traversal protection in `backend/open_webui/routers/audio.py` used `os.path.realpath(file_path).startswith(os.path.realpath(file_dir))` to verify if a file was within a directory.
**Learning:** Using `startswith` for path validation is insecure. A directory like `/cache/audio/transcriptions_bypass` will successfully `startswith` `/cache/audio/transcriptions`. This is known as a partial directory name bypass.
**Prevention:** Always use `os.path.commonpath([base_dir, target_path]) == base_dir` or ensure `os.sep` is appended to the base directory path when comparing path strings.
