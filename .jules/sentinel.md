## 2025-02-26 - Prevent Argument Injection in pip install
**Vulnerability:** Argument Injection allowing malicious pip index-url injection (RCE) via plugin requirements
**Learning:** Passing user-controlled arrays directly to `subprocess.check_call` allows users to specify command line flags if they provide strings starting with `-`.
**Prevention:** Always sanitize user input to remove strings starting with `-` when they should be positional arguments, and use the `--` delimiter to instruct the program (like pip) to stop parsing options.
