import os
import sys

def test_startswith_bypass():
    cache_dir = os.path.abspath("/app/data/cache")
    malicious_path = os.path.abspath("/app/data/cache_bypass/secret.txt")

    # Old logic
    assert malicious_path.startswith(cache_dir) == True, "The old logic should be bypassed"

    # New logic
    assert os.path.commonpath([cache_dir, malicious_path]) != cache_dir, "The new logic should block the bypass"

    print("Path traversal logic tests passed successfully.")

if __name__ == "__main__":
    test_startswith_bypass()
