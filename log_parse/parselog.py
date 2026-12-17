import sys


def parse_build_log(log_path, report_path):
    errors = set()
    warnings = set()

    with open(log_path, "r", encoding="utf-8") as f:
        for line in f:
            clean_line = line.strip()
            lower_line = clean_line.lower()

            if "error:" in lower_line:
                errors.add(clean_line)
            elif "warning:" in lower_line:
                warnings.add(clean_line)

    with open(report_path, "w", encoding="utf-8") as out:
        out.write(f"Unique Errors: {len(errors)}\n")
        for err in sorted(errors):
            out.write(f"  - {err}\n")

        out.write(f"\nUnique Warnings: {len(warnings)}\n")
        for warn in sorted(warnings):
            out.write(f"  - {warn}\n")

    return len(errors), len(warnings)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python parselog.py <log_path> <report_path>")
        sys.exit(1)

    error_count, warning_count = parse_build_log(sys.argv[1], sys.argv[2])
    print(f"Done. Found {error_count} unique errors and {warning_count} unique warnings.")