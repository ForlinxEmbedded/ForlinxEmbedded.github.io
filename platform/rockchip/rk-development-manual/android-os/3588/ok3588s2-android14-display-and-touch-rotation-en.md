# OK3588S2 Android 14 Display and Touch Rotation

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## Background

Display and touch rotation.

## Specific Modifications

### Display Rotation

`OK3588s2-android14-source/device/rockchip/rk3588/ok3588s2_c/ok3588s2_c.mk`

```shell
include device/rockchip/common/build/rockchip/DynamicPartitions.mk
+include device/rockchip/rk3588/ok3588s2_c/BoardConfig.mk
+include device/rockchip/common/BoardConfig.mk
$(call inherit-product, device/rockchip/rk3588/device.mk)
$(call inherit-product, device/rockchip/common/device.mk)
$(call inherit-product, frameworks/native/build/tablet-10in-xhdpi-2048-dalvik-heap.mk)
$(call inherit-product, vendor/forlinx/forlinx.mk)

DEVICE_PACKAGE_OVERLAYS += $(LOCAL_PATH)/../overlay

PRODUCT_CHARACTERISTICS := tablet

PRODUCT_NAME := ok3588s2_c
PRODUCT_DEVICE := ok3588s2_c
PRODUCT_BRAND := rockchip
PRODUCT_MODEL := ok3588s2_c
PRODUCT_MANUFACTURER := rockchip
PRODUCT_AAPT_PREF_CONFIG := mdpi
#
## add Rockchip properties
#
+SF_PRIMARY_DISPLAY_ORIENTATION := 90
PRODUCT_PROPERTY_OVERRIDES += ro.sf.lcd_density=160
PRODUCT_PROPERTY_OVERRIDES += ro.wifi.sleep.power.down=true
PRODUCT_PROPERTY_OVERRIDES += persist.wifi.sleep.delay.ms=0
PRODUCT_PROPERTY_OVERRIDES += persist.bt.power.down=true
```

### Touch Rotation

```shell
diff --git a/frameworks/native/services/inputflinger/reader/mapper/TouchInputMapper.cpp b/frameworks/native/services/inputflinger/reader/mapper/TouchInputMapper.cpp
index ca9f1ba4ae1..70ca9f2d7a4 100644
--- a/frameworks/native/services/inputflinger/reader/mapper/TouchInputMapper.cpp
+++ b/frameworks/native/services/inputflinger/reader/mapper/TouchInputMapper.cpp
@@ -992,6 +992,23 @@ void TouchInputMapper::configureInputDevice(nsecs_t when, bool* outResetNeeded)
         const bool viewportDisplayIdChanged = mViewport.displayId != newViewport.displayId;
         mViewport = newViewport;
 
+        char property_data[128];
+        property_get("ro.surface_flinger.primary_display_orientation", property_data, NULL);
+        ALOGI("ok3588s2 property_data:%s..", property_data);
+
+        if (strstr(property_data, "ORIENTATION_90")) {
+            mParameters.orientation = ui::ROTATION_90;
+        } else if (strstr(property_data, "ORIENTATION_180")) {
+            mParameters.orientation = ui::ROTATION_180;
+        } else if (strstr(property_data, "ORIENTATION_270")) {
+            mParameters.orientation = ui::ROTATION_270;
+        }
+
         if (mDeviceMode == DeviceMode::DIRECT || mDeviceMode == DeviceMode::POINTER) {
             const auto oldDisplayBounds = mDisplayBounds;
 

```

### Updating the Library Files

To apply the updated effect on the board, you must either perform a **full build** or update the library files separately.

The following uses OK3588s2-android14 as an example.

After the touch framework is modified, the library files must be updated separately.

```shell
forlinx@ubuntu:/mnt/data/3588s2/OK3588s2-android14-source$ mm libinputreader -j 8
```

Replace the library files on the board.

```shell
adb root && adb remount
adb push out/target/product/ok3588s2_c/system/lib64/libinputreader.so /system/lib64/
adb push out/target/product/ok3588s2_c/system/lib/libinputreader.so    /system/lib/
adb reboot
```
