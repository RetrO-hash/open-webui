## 2026-04-16 - [Path Traversal bypass using startswith()]
**Vulnerability:** Path traversal checks implemented with python's startswith() allow partial directory bypasses (e.g. '/cache_bypass' bypassing '/cache' check).
**Learning:** String comparisons are inadequate for path validation because they do not understand directory boundaries.
**Prevention:** Use os.path.commonpath() or strictly append os.sep to the directory base path before the startswith() check.
