ECU ?= BCM
MY ?= 24
ifeq ($(MY),24.25)
YEAR := 2425
else ifeq ($(MY),24)
YEAR := 2400
else
$(error MY must be 24 or 24.25)
endif
ifeq ($(ECU),BCM)
APP := src/bcm.c
else ifeq ($(ECU),ELM)
APP := src/elm.c
else
$(error ECU must be BCM or ELM)
endif

OUT := build/$(ECU)_MY$(MY)
DEFS := -DECU_$(ECU) -DMODEL_YEAR=$(YEAR)
CFLAGS := -Wall -Wextra -Werror -Iinclude $(DEFS)
ARMFLAGS := -mcpu=cortex-m3 -mthumb -ffreestanding -ffunction-sections -fdata-sections
SRC := $(APP) src/hal.c

.PHONY: all test clean
all:
	mkdir -p $(OUT)
	arm-none-eabi-gcc $(CFLAGS) $(ARMFLAGS) $(SRC) src/main.c src/startup.c -T linker/stm32.ld -nostdlib -Wl,-Map=$(OUT)/firmware.map -o $(OUT)/firmware.elf -lgcc
	arm-none-eabi-objcopy -O binary $(OUT)/firmware.elf $(OUT)/firmware.bin
	arm-none-eabi-objcopy -O ihex $(OUT)/firmware.elf $(OUT)/firmware.hex

test:
	mkdir -p $(OUT)
	gcc $(CFLAGS) $(SRC) tests/test_ecu.c -o $(OUT)/test
	./$(OUT)/test

clean:
	rm -rf build
