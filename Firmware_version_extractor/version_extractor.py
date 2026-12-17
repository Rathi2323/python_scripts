import sys

if len(sys.argv) != 2:
    print("Usage: python version_extractor.py <header_file>")
    sys.exit(1)
    
header_file = sys.argv[1]
versions = {}
targets = ("FW_MAJOR_VERSION", "FW_MINOR_VERSION", "FW_PATCH_VERSION")

with open(header_file,"r", encoding="utf-8") as file:
    for lines in file:
       for target in targets:
           if target in lines:
            for word in lines.split():
              if word.isdigit():
                versions[target] = word
                
result = ".".join(versions[t] for t in targets)
print(f"Firmware Version is {result}")

    
    