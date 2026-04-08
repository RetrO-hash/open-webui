## 2024-05-24 - Path Traversal bypass via startswith
**Vulnerability:** String-based path traversal check using startswith() bypassed by partial directory name matches.
**Learning:** Checking startswith() is insufficient when directory names share a prefix.
**Prevention:** Use os.path.commonpath() to verify the resolved path remains inside the intended directory.
