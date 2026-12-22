#!/usr/bin/env -S PYTHONPATH=../../../tools/extract-utils python3
#
# SPDX-FileCopyrightText: The LineageOS Project
# SPDX-License-Identifier: Apache-2.0
#

from extract_utils.fixups_blob import (
    blob_fixup,
    blob_fixups_user_type,
)
from extract_utils.fixups_lib import (
    lib_fixup_remove,
    lib_fixups,
    lib_fixups_user_type,
)
from extract_utils.main import (
    ExtractUtils,
    ExtractUtilsModule,
)

namespace_imports = [
    'device/motorola/merc',
    'hardware/mediatek',
    'hardware/motorola',
]


def lib_fixup_vendor_suffix(lib: str, partition: str, *args, **kwargs):
    return f'{lib}_{partition}' if partition == 'vendor' else None


lib_fixups: lib_fixups_user_type = {
    **lib_fixups,
    'vendor.mediatek.hardware.bluetooth.audio-V1-ndk': lib_fixup_remove,
    'libcomposer_ext': lib_fixup_vendor_suffix,
    'libformatter': lib_fixup_vendor_suffix,
}

blob_fixups: blob_fixups_user_type = {
     'vendor/lib64/mt6899/libaalservice.so': blob_fixup()
	.replace_needed('android.hardware.sensors-V2-ndk.so', 'android.hardware.sensors-V3-ndk.so'),
     'vendor/lib64/mt6899/libpqconfig.so': blob_fixup()
	.replace_needed('android.hardware.sensors-V2-ndk.so', 'android.hardware.sensors-V3-ndk.so'),
     'vendor/lib64/hw/android.hardware.soundtrigger3-impl.so': blob_fixup()
	.replace_needed('android.hardware.soundtrigger3-V2-ndk.so', 'android.hardware.soundtrigger3-V4-ndk.so'),
     'vendor/lib64/hw/android.hardware.audio.effect.aidl-impl-mediatek.so': blob_fixup()
	.replace_needed('android.hardware.audio.effect-V2-ndk.so', 'android.hardware.audio.effect-V4-ndk.so')
	.replace_needed('android.media.audio.common.types-V3-ndk.so', 'android.media.audio.common.types-V5-ndk.so'),
     'vendor/lib64/hw/audio.primary.mt6899.so': blob_fixup()
	.replace_needed('android.hardware.audio.effect-V2-ndk.so', 'android.hardware.audio.effect-V4-ndk.so')
	.replace_needed('vendor.mediatek.hardware.bluetooth.audio-V1-ndk.so', 'vendor.mediatek.hardware.bluetooth.audio-V5-ndk.so')
	.replace_needed('android.hardware.bluetooth.audio-V4-ndk.so', 'android.hardware.bluetooth.audio-V6-ndk.so'),
     'vendor/lib64/libbluetooth_audio_session_aidl_mtk.so': blob_fixup()
	.replace_needed('vendor.mediatek.hardware.bluetooth.audio-V1-ndk.so', 'vendor.mediatek.hardware.bluetooth.audio-V5-ndk.so')
	.replace_needed('android.hardware.bluetooth.audio-V4-ndk.so', 'android.hardware.bluetooth.audio-V6-ndk.so'),
     'vendor/lib64/android.hardware.bluetooth.audio-impl-mediatek.so': blob_fixup()
	.replace_needed('vendor.mediatek.hardware.bluetooth.audio-V1-ndk.so', 'vendor.mediatek.hardware.bluetooth.audio-V5-ndk.so')
	.replace_needed('android.hardware.bluetooth.audio-V4-ndk.so', 'android.hardware.bluetooth.audio-V6-ndk.so'),
     'vendor/lib64/hw/vendor.mediatek.hardware.bluetooth.audio@2.1-impl.so': blob_fixup()
	.replace_needed('vendor.mediatek.hardware.bluetooth.audio-V1-ndk.so', 'vendor.mediatek.hardware.bluetooth.audio-V5-ndk.so')
	.replace_needed('android.hardware.bluetooth.audio-V4-ndk.so', 'android.hardware.bluetooth.audio-V6-ndk.so'),
     'vendor/lib64/hw/vendor.mediatek.hardware.bluetooth.audio@2.2-impl.so': blob_fixup()
	.replace_needed('vendor.mediatek.hardware.bluetooth.audio-V1-ndk.so', 'vendor.mediatek.hardware.bluetooth.audio-V5-ndk.so')
	.replace_needed('android.hardware.bluetooth.audio-V4-ndk.so', 'android.hardware.bluetooth.audio-V6-ndk.so'),
     'vendor/lib64/android.hardware.audio.core-impl-mediatek.so': blob_fixup()
	.replace_needed('android.hardware.bluetooth.audio-V4-ndk.so', 'android.hardware.bluetooth.audio-V6-ndk.so')
	.replace_needed('android.hardware.audio.core.sounddose-V2-ndk.so', 'android.hardware.audio.core.sounddose-V4-ndk.so')
	.replace_needed('android.hardware.audio.core-V2-ndk.so', 'android.hardware.audio.core-V4-ndk.so')
	.replace_needed('android.media.audio.common.types-V3-ndk.so', 'android.media.audio.common.types-V5-ndk.so'),
     'vendor/lib64/libaudioprimarydevicehalifclient.so': blob_fixup()
	.replace_needed('android.hardware.audio.core-V2-ndk.so', 'android.hardware.audio.core-V4-ndk.so'),
     'vendor/bin/hw/android.hardware.audio.service-aidl.mediatek': blob_fixup()
	.replace_needed('android.hardware.soundtrigger3-V2-ndk.so', 'android.hardware.soundtrigger3-V4-ndk.so')
	.replace_needed('android.hardware.audio.core-V2-ndk.so', 'android.hardware.audio.core-V4-ndk.so')
	.replace_needed('android.hardware.bluetooth.audio-V4-ndk.so', 'android.hardware.bluetooth.audio-V6-ndk.so')
	.replace_needed('android.hardware.audio.core.sounddose-V2-ndk.so', 'android.hardware.audio.core.sounddose-V4-ndk.so')
	.replace_needed('android.media.audio.common.types-V3-ndk.so', 'android.media.audio.common.types-V5-ndk.so'),
     'vendor/lib64/libspeech_enh_lib.so': blob_fixup()
	.fix_soname(),
     'vendor/lib64/hw/mt6899/mapper.mediatek.so': blob_fixup()
	.replace_needed('android.hardware.graphics.common-V5-ndk.so', 'android.hardware.graphics.common-V7-ndk.so'),
     'vendor/lib64/hw/mt6899/android.hardware.graphics.allocator-V2-mediatek.so': blob_fixup()
	.replace_needed('android.hardware.graphics.common-V5-ndk.so', 'android.hardware.graphics.common-V7-ndk.so'),
     'vendor/lib64/vendor.mediatek.hardware.pq_aidl-V2-ndk.so': blob_fixup()
	.replace_needed('android.hardware.graphics.common-V5-ndk.so', 'android.hardware.graphics.common-V7-ndk.so'),
     'vendor/lib64/vendor.mediatek.hardware.pq_aidl-V4-ndk.so': blob_fixup()
	.replace_needed('android.hardware.graphics.common-V5-ndk.so', 'android.hardware.graphics.common-V7-ndk.so'),
     'vendor/lib64/vendor.mediatek.hardware.pq_aidl-V7-ndk.so': blob_fixup()
	.replace_needed('android.hardware.graphics.common-V4-ndk.so', 'android.hardware.graphics.common-V7-ndk.so'),
     'vendor/lib64/libgpud.so': blob_fixup()
	.replace_needed('android.hardware.graphics.common-V5-ndk.so', 'android.hardware.graphics.common-V7-ndk.so'),
     'vendor/bin/hw/mt6899/android.hardware.graphics.allocator-V2-service-mediatek.mt6899': blob_fixup()
	.replace_needed('android.hardware.graphics.common-V5-ndk.so', 'android.hardware.graphics.common-V7-ndk.so'),
     'vendor/lib64/egl/mt6899/libGLES_mali.so': blob_fixup()
	.replace_needed('android.hardware.graphics.common-V5-ndk.so', 'android.hardware.graphics.common-V7-ndk.so'),
     'vendor/lib64/libcodec2_fsr.so': blob_fixup()
	.replace_needed('android.hardware.graphics.common-V5-ndk.so', 'android.hardware.graphics.common-V7-ndk.so'),
     'vendor/lib64/libcodec2_vpp_AISR_plugin.so': blob_fixup()
	.replace_needed('android.hardware.graphics.common-V5-ndk.so', 'android.hardware.graphics.common-V7-ndk.so'),
     'vendor/lib64/libcodec2_vpp_AIMEMC_plugin.so': blob_fixup()
	.replace_needed('android.hardware.graphics.common-V5-ndk.so', 'android.hardware.graphics.common-V7-ndk.so'),

}  # fmt: skip

module = ExtractUtilsModule(
    'merc',
    'motorola',
    blob_fixups=blob_fixups,
    lib_fixups=lib_fixups,
    namespace_imports=namespace_imports,
)

if __name__ == '__main__':
    utils = ExtractUtils.device(module)
    utils.run()
