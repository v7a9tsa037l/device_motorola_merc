#
# Copyright (C) 2026 Halcyon Project
#
# SPDX-License-Identifier: Apache-2.0
#

# Inherit from those products. Most specific first.
$(call inherit-product, $(SRC_TARGET_DIR)/product/core_64_bit_only.mk)
$(call inherit-product, $(SRC_TARGET_DIR)/product/full_base_telephony.mk)

# Inherit from Halcyon's configuration.
$(call inherit-product, vendor/halcyon/config/common.mk)

# Inherit from the custom device configuration.
$(call inherit-product, device/motorola/merc/device.mk)

# Device identifier
PRODUCT_BRAND := motorola
PRODUCT_DEVICE := merc
PRODUCT_NAME := halcyon_merc
PRODUCT_MANUFACTURER := motorola
PRODUCT_MODEL := moto edge 70 pro 

PRODUCT_GMS_CLIENTID_BASE := android-motorola

# Build fingerprint from phone
PRODUCT_BUILD_PROP_OVERRIDES += \
    BuildDesc="merc_g_sys-user 16 W3WMS36.40-75-5-2 defc86-b0137 release-keys" \
    BuildFingerprint=motorola/merc_g_sys/merc:16/W3WMS36.40-75-5-2/defc86-b0137:user/release-keys \
    DeviceProduct=merc_g_sys