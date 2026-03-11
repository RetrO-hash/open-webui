## 2024-05-18 - RCE in default Tool Template
**Vulnerability:** The default `calculator` tool template used `eval(equation)` which allows arbitrary python code execution.
**Learning:** Even commented code templates or examples can be dangerous if a user directly deploys them. Standard Python `eval` with an empty dictionary is not secure due to introspection loopholes.
**Prevention:** Use `ast.parse` to safely evaluate only math syntax, and never use `eval` for evaluating arbitrary user input.
