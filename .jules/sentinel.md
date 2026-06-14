## 2024-05-24 - Sentinel: Path Traversal Vulnerability Fix
**Vulnerability:** Weak path traversal mitigation using `startswith()` string matching which can be bypassed using partial directory names (e.g. `../cache_bypass`).
**Learning:** `os.path.realpath()` or `os.path.abspath()` coupled with `startswith()` is not sufficient since it performs string-based matching, not path-based structural matching.
**Prevention:** Always use `os.path.commonpath()` when verifying that a derived path strictly resides inside an intended base directory in Python.
