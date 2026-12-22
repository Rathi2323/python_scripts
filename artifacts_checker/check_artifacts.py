import os
import sys

def check_artifacts(build_dir):
    if not os.path.isdir(build_dir):
        print(f"FAIL: Missing folder -> {build_dir}")
        return False
    all_passed = True
    found_any = False
    for filename in os.listdir(build_dir):
        if filename.endswith(expected_extensions):
            file = os.path.join(build_dir, filename)
            found_any = True
            
            size = os.path.getsize(file)
            if size==0:
                print(f"FAIL: Empty file(0 bytes) -> {file}")
                all_passed = False
            else:
                print(f"PASS: {file} ({size} bytes)")  
    if not found_any:
        print(f"FAIL: No artifact files found in {build_dir}")
        return False
    else:             
        return all_passed

if len(sys.argv) != 2:
    print("Usage: python check_artifacts.py <build_dir>")
    sys.exit(1)
    
build_dir = sys.argv[1]
expected_extensions = (".elf",".hex",".bin",".map")

if not check_artifacts(build_dir):
    print("Artifact verification Failed.")
    sys.exit(1)
    
print("All Artifacts verified successfully")