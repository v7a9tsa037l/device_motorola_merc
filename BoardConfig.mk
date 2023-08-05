#
# Copyright (C) 2026 Halcyon Project
#
# SPDX-License-Identifier: Apache-2.0
#

DEVICE_PATH := device/motorola/merc

# Bootloader
TARGET_BOOTLOADER_BOARD_NAME := merc
TARGET_NO_BOOTLOADER := true

# Display
TARGET_SCREEN_DENSITY := 480

# Platform
TARGET_BOARD_PLATFORM := mt6899

# SEPolicy
include device/mediatek/sepolicy_vndr/SEPolicy.mk

# Inherit proprietary blobs
include vendor/motorola/merc/BoardConfigVendor.mk

