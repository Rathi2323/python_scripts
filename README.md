# CI/CD & Embedded Build Automation Python Scripts

![Python CI verification](https://github.com/Rathi2323/python_scripts/actions/workflows/python-ci.yml/badge.svg)

A collection of Python scripting tools built for embedded software CI/CD pipelines, build automation, and release validation. All scripts are automatically verified using GitHub Actions.

## Tools Overview

| Tool | Directory | Description |
| :--- | :--- | :--- |
| **Build Log Parser** | `log_parse/` | Scans compiler build logs to extract unique errors and warnings into a clean summary report. |
| **Firmware Version Extractor** | `Firmware_version_extractor/` | Parses a C header file (`.h`) for `FW_MAJOR_VERSION`, `FW_MINOR_VERSION`, and `FW_PATCH_VERSION` macros and outputs the semantic version. |
| **Linker `.map` Memory Checker** | `map_memory_checker/` | Parses ARM GCC linker `.map` files to calculate used Flash (`.text` + `.rodata` + `.data`) and RAM (`.data` + `.bss`), enforcing CI threshold limits. |

## Usage

### 1. Build Log Parser
```bash
python log_parse/parselog.py log_parse/build.log build_summary.txt
```

### 2. Firmware Version Extractor
```bash
python Firmware_version_extractor/version_extractor.py Firmware_version_extractor/firmware_version.h
```

### 3. Linker `.map` Memory Checker
```bash
python map_memory_checker/check_map.py map_memory_checker/sample_firmware.map
```
- **Default CI Limits:** `FLASH` ≤ 85.0%, `RAM` ≤ 80.0%.
- Exits with status code `1` if memory usage exceeds the configured threshold or if `FLASH`/`RAM` regions are missing.

## CI/CD Pipeline

The repository includes a GitHub Actions workflow (`.github/workflows/python-ci.yml`) that runs on every push and pull request to `main`:
1. Syntax-checks all Python scripts using `python -m compileall .`.
2. Runs `parselog.py`, `version_extractor.py`, and `check_map.py` against sample embedded artifacts.
3. Combines the outputs and uploads `build_summary.txt` as a downloadable CI artifact (`build-summary-report`).