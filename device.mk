#
# Copyright (C) 2026 Halcyon Project
#
# SPDX-License-Identifier: Apache-2.0
#

# Soong namespaces
PRODUCT_SOONG_NAMESPACES += \
    $(LOCAL_PATH)

# Inherit proprietary targets
$(call inherit-product, vendor/motorola/merc/merc-vendor.mk)