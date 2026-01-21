import time
import sys

PROTECTED_FILE = "protected_file.txt"

def unauthorized_access():
    """
    Repeatedly attempts unauthorized file access
    and reports PermissionError explicitly.
    """
    print("[ACCESS ATTACK] Unauthorized access process started", flush=True)

    while True:
        try:
            with open(PROTECTED_FILE, "r") as f:
                f.read()
        except PermissionError:
            # Explicit signal to parent via stdout
            print("[ACCESS_VIOLATION] Permission denied", flush=True)
        except FileNotFoundError:
            print("[ACCESS_VIOLATION] File not found", flush=True)

        time.sleep(1)

if __name__ == "__main__":
    unauthorized_access()
