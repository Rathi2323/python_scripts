# Multi-Variant ECU Build and Release Pipeline
Simplified BCM (door lock) and ELM (headlamp, indicator) firmware for MY24 and MY24.25, with simulated hardware.

    make test ECU=BCM MY=24.25   # host tests (gcc)
    make all  ECU=ELM MY=24      # ARM build (arm-none-eabi-gcc)

CI builds all four variants, reuses the repository's Python checks, and packages each one with a SHA-256 checksum.
Pushing a tag such as `v1.0.0` publishes a release. Keep the tag equal to the version in `include/firmware_version.h`.
