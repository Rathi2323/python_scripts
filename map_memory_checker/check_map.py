import sys

if len(sys.argv) != 2:
    print("Usage: python check_map.py <.map file>")
    sys.exit(1)

input_file = sys.argv[1]
regions = ("FLASH","RAM")
sections = (".text", ".rodata", ".data", ".bss")
memory = {} 
section_sizes = {}
FLASH_LIMIT = 85.0
RAM_LIMIT = 80.0

with open(input_file, "r") as map_file:
    for line in map_file:
        parts = line.split()
        if len(parts)>=3 and parts[0] in regions:
            region_name = parts[0]
            length = parts[2]
            memory[region_name] = int(length,16)
        elif line.startswith(".") and len(parts)>=3 and parts[0] in sections:
            section_name = parts[0]
            length = parts[2]
            section_sizes[section_name] = int(length,16)
            
if memory.get("FLASH",0)==0 or memory.get("RAM",0)==0:
    print("Error: Missing or zero FLASH/RAM region in map file.")
    sys.exit(1)
                    
for region in regions:
    size = memory.get(region, "Not found")
    print(f"{region} length  : {size} bytes")
   
for section in sections:
    size = section_sizes.get(section, "Not found")
    print(f"{section} length : {size} bytes") 
    
flash_used = section_sizes.get(".text", 0) + section_sizes.get(".rodata", 0) + section_sizes.get(".data", 0)
ram_used = section_sizes.get(".data", 0) + section_sizes.get(".bss", 0)
    
flash_pct = (flash_used / memory["FLASH"]) * 100
ram_pct = (ram_used / memory["RAM"]) * 100

print(f"FLASH used  : {flash_pct:.2f}%")
print(f"RAM used    : {ram_pct:.2f}%")

if flash_pct > FLASH_LIMIT or ram_pct > RAM_LIMIT:
    print("WARNING!! Memory exceeding the set limit! Exiting..")
    sys.exit(1)
    
else:
    print("Build Success!!")