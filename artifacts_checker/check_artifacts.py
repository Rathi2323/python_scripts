import os
import sys

def check_artifacts(filepath):
    if not os.path.exists(filepath):
        print(f"FAIL: Missing file -> {filepath}")
        return False
    
    size = os.path.getsize(filepath)
    if size==0:
        print(f"FAIL: Empty file(0 bytes) -> {filepath}")
        return False
    
    print(f"PASS: {filepath} ({size} bytes)")
    return True

if len(sys.argv) <= 1:
    print("Usage: python check_artifacts.py <file1> <file2> ...")
    sys.exit(1)
    
expected_files = sys.argv[1:]
all_passed = True

for filepath in expected_files:
    if not check_artifacts(filepath):
        all_passed = False

if not all_passed:
    print("Artifact verification Failed.")
    sys.exit(1)
    
print("All Artifacts verified successfully")