import hashlib
import sys
import zipfile
from pathlib import Path


def main():
    if len(sys.argv) != 3:
        print("Usage: python package_release.py <build_dir> <version>")
        sys.exit(1)

    build_dir, version = Path(sys.argv[1]), sys.argv[2]
    package = build_dir.parent / f"{build_dir.name}_v{version}.zip"

    with zipfile.ZipFile(package, "w", zipfile.ZIP_DEFLATED) as archive:
        for name in ("firmware.elf", "firmware.bin", "firmware.map", "firmware.hex", "build_summary.txt"):
            archive.write(build_dir / name, name)

    digest = hashlib.sha256(package.read_bytes()).hexdigest()
    Path(f"{package}.sha256").write_text(f"{digest}  {package.name}\n")
    print(f"Created {package}")


if __name__ == "__main__":
    main()
