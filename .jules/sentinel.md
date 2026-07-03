## 2024-07-03 - Path Traversal via URL-encoded Filename
**Vulnerability:** The `parse_huggingface_url` function extracted filenames from URLs without unquoting them. This allowed URL-encoded path traversal sequences (e.g., `..%2f..%2f`) to bypass basic checks and be written verbatim to disk.
**Learning:** URL components often retain their encoding when parsed by `urllib.parse`. If they are later decoded implicitly (e.g., when the filename is used in a system call or by a web client), it can lead to path traversal vulnerabilities, opening a vector for Remote Code Execution.
**Prevention:** Always explicitly URL-decode (`unquote`) extracted components and apply strict sanitization (e.g., `os.path.basename`) before using them in file paths.
