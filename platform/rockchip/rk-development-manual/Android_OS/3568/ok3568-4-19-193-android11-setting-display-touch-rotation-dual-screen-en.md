# OK3568 4.19.193 Android 11 Setting the Default Display and Touch Rotation Angle (One Primary and One Secondary Screen)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 05/08/2026 | V1.0 | Initial release |

## 1. Introduction

Symptom: some customers only want to set the default screen rotation angle without adding a UI, and want touch to rotate with the display. To set only the default angle, refer to the following.

Two screens were used in this test: a Forlinx 1024x600 MIPI screen and a 1280x800 LVDS screen. First determine which screen the system recognizes as the **primary display** and which as the **secondary display**. You can use `dumpsys display` to check `FLAG_DEFAULT_DISPLAY`, for example `adb shell dumpsys display | grep -B1 "FLAG_DEFAULT_DISPLAY"`. Only the screen with `FLAG_DEFAULT_DISPLAY` is the primary display. In this test, the 1280x800 LVDS is the primary screen; the primary display and touch rotate 90 degrees and the secondary display and touch rotate 270 degrees.

## 2. Modification Method

### Display Rotation

#### Primary Screen

```diff
diff --git a/device/rockchip/rk356x/BoardConfig.mk b/device/rockchip/rk356x/BoardConfig.mk
index e2773c1369..68dcf6222d 100644
--- a/device/rockchip/rk356x/BoardConfig.mk
+++ b/device/rockchip/rk356x/BoardConfig.mk
@@ -26,7 +26,7 @@ PRODUCT_KERNEL_DTS ?= rk3568-evb1-ddr4-v10
 PRODUCT_KERNEL_CONFIG ?= rockchip_defconfig
 
 # BOARD_AVB_ENABLE := true
-SF_PRIMARY_DISPLAY_ORIENTATION := 0
+SF_PRIMARY_DISPLAY_ORIENTATION := 90
 
 # Disable emulator for "make dist" until there is a 64-bit qemu kernel
 BUILD_EMULATOR := false
```

### Secondary Screen
`0` = 0°, `1` = 90°, `2` = 180°, `3` = 270°

```diff
diff --git a/device/rockchip/rk356x/device.mk b/device/rockchip/rk356x/device.mk
index 9b34f60d8e..22667ca36c 100644
--- a/device/rockchip/rk356x/device.mk
+++ b/device/rockchip/rk356x/device.mk
@@ -97,7 +97,9 @@ PRODUCT_PROPERTY_OVERRIDES += \
                 ro.kernel.android.checkjni=0 \
                 ro.build.shutdown_timeout=6 \
                 persist.enable_task_snapshots=false \
-                ro.vendor.frameratelock=true
+                ro.vendor.frameratelock=true \
+                persist.sys.rotation.efull-1=true \
+                persist.sys.rotation.einit-1=3
 
 #
 #add for camera aiq2.0
```

Allow the SELinux context of the property.

```diff
diff --git a/device/rockchip/common/sepolicy/private/property_contexts b/device/rockchip/common/sepolicy/private/property_contexts
index 8e00910c31..d351594d22 100644
--- a/device/rockchip/common/sepolicy/private/property_contexts
+++ b/device/rockchip/common/sepolicy/private/property_contexts
@@ -96,3 +96,5 @@ persist.vendor.flash_of_path        u:object_r:debug_prop:s0
 persist.vendor.fake_data_role           u:object_r:debug_prop:s0
 #rk vulkan support
 persist.vendor.rk_vulkan                u:object_r:debug_prop:s0
+persist.sys.rotation.efull-1            u:object_r:debug_prop:s0
+persist.sys.rotation.einit-1            u:object_r:debug_prop:s0
```

### Touch Rotation
#### Primary Screen

```diff
diff --git a/frameworks/native/services/inputflinger/reader/mapper/TouchInputMapper.cpp b/frameworks/native/services/inputflinger/reader/mapper/TouchInputMapper.cpp
index 99a572a5fd..951c3cd525 100644
--- a/frameworks/native/services/inputflinger/reader/mapper/TouchInputMapper.cpp
+++ b/frameworks/native/services/inputflinger/reader/mapper/TouchInputMapper.cpp
@@ -22,6 +22,7 @@
 #include "CursorScrollAccumulator.h"
 #include "TouchButtonAccumulator.h"
 #include "TouchCursorInputMapperCommon.h"
+#include <cutils/properties.h>
 
 namespace android {
 
@@ -668,6 +669,19 @@ void TouchInputMapper::configureSurface(nsecs_t when, bool* outResetNeeded) {
     if (viewportChanged) {
         mViewport = *newViewport;
 
+        // Only process the primary display
+        if (mViewport.type == ViewportType::VIEWPORT_INTERNAL) {
+            char property_data[128];
+            property_get("ro.surface_flinger.primary_display_orientation", property_data, "");
+            if (strstr(property_data, "ORIENTATION_90")) {
+                mViewport.orientation = (mViewport.orientation + DISPLAY_ORIENTATION_90) % 4;
+            } else if (strstr(property_data, "ORIENTATION_180")) {
+                mViewport.orientation = (mViewport.orientation + DISPLAY_ORIENTATION_180) % 4;
+            } else if (strstr(property_data, "ORIENTATION_270")) {
+                mViewport.orientation = (mViewport.orientation + DISPLAY_ORIENTATION_270) % 4;
+            }
+        }
+
         if (mDeviceMode == DEVICE_MODE_DIRECT || mDeviceMode == DEVICE_MODE_POINTER) {
             // Convert rotated viewport to natural surface coordinates.
             int32_t naturalLogicalWidth, naturalLogicalHeight;

```

### Secondary Screen

The secondary screen display orientation has already been rotated with `persist.sys.rotation.einit-1`, but the touch direction/position has not rotated with it.

Find the uniqueId of the secondary screen in the system:

```bash
adb shell dumpsys display | grep -E "DisplayDeviceInfo"
```

![Display information](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-setting-display-touch-rotation-dual-screen-en/1785914961811_1d0afd6e_37e8_4b73_830c_219ffaef12d9.png)

Note that the preceding "HDMI screen" can be ignored; HDMI was not enabled in this test, and this is a source-code description issue. Just focus on the resolution. The secondary screen is 1024x600, so it is the MIPI screen, and its uniqueId in the system is `local:1`.

Write an `.idc` file to associate touch with the target screen.

Note that an `.idc` file cannot have an arbitrary name. When Android loads a touch device, it uses the device's identity information to **construct a fixed-rule file name** and then looks for a file with that name in several fixed directories. If the file name does not match, the `.idc` will not be loaded and the `touch.displayId` inside will not take effect.

**Rule**: use the `getevent -il` command to get the `name:` string of the corresponding touch chip:

```bash
add device 4: /dev/input/event2
  bus:      0018
  vendor    0000
  product   0000
  version   0000
  name:     "generic ft5x06 (79)"
  location: ""
  id:       ""
  version:  1.0.1
  events:
    KEY (0001): BTN_TOUCH
    ABS (0003): ABS_X                 : value 508, min 0, max 1023, fuzz 0, flat 0, resolution 0
                ABS_Y                 : value 318, min 0, max 599, fuzz 0, flat 0, resolution 0
                ABS_MT_SLOT           : value 0, min 0, max 4, fuzz 0, flat 0, resolution 0
                ABS_MT_POSITION_X     : value 0, min 0, max 1023, fuzz 0, flat 0, resolution 0
                ABS_MT_POSITION_Y     : value 0, min 0, max 599, fuzz 0, flat 0, resolution 0
                ABS_MT_TRACKING_ID    : value 0, min 0, max 65535, fuzz 0, flat 0, resolution 0
  input props:
    INPUT_PROP_DIRECT
```

Or use `cat /proc/bus/input/devices` to get the `name:` string of the corresponding touch chip:

```plain
I: Bus=0018 Vendor=0000 Product=0000 Version=0000
N: Name="generic ft5x06 (79)"
P: Phys=
S: Sysfs=/devices/platform/fe5b0000.i2c/i2c-2/2-0038/input/input2
U: Uniq=
H: Handlers=event2 dmcfreq cpufreq
B: PROP=2
B: EV=b
B: KEY=400 0 0 0 0 0
B: ABS=260800000000003
```

Replace **every character that is not a letter, digit, `-` or `_`** with an underscore `_`, then append the `.idc` suffix to the result to form the file name.

In this example, the secondary screen touch device name is `generic ft5x06 (79)` (found with `getevent -il` in step 1). Replacing character by character:

```plain
g  e  n  e  r  i  c     f  t  5  x  0  6     (  7  9  )
g  e  n  e  r  i  c  _  f  t  5  x  0  6  _  _  7  9  _
```

Therefore, add `device/rockchip/rk356x/generic_ft5x06__79_.idc`:

```properties
touch.deviceType = touchScreen
touch.orientationAware = 1
touch.displayId = local:1
```

The value of `touch.displayId` is the `uniqueId` of the target screen obtained earlier; the rest does not need to be changed.

Append to `device/rockchip/rk356x/device.mk`:

```diff
diff --git a/device/rockchip/rk356x/device.mk b/device/rockchip/rk356x/device.mk
index 22667ca36c..98ac53c946 100644
--- a/device/rockchip/rk356x/device.mk
+++ b/device/rockchip/rk356x/device.mk
@@ -101,6 +101,9 @@ PRODUCT_PROPERTY_OVERRIDES += \
                 persist.sys.rotation.efull-1=true \
                 persist.sys.rotation.einit-1=3
 
+PRODUCT_COPY_FILES += \
+    $(LOCAL_PATH)/generic_ft5x06__79_.idc:$(TARGET_COPY_OUT_VENDOR)/usr/idc/generic_ft5x06__79_.idc
+
 #
 #add for camera aiq2.0
 #
```

After the modification, perform a full build. After flashing and booting, the boot animation and desktop have rotated: the primary screen rotates 90 degrees clockwise, the secondary screen rotates 270 degrees clockwise, and touch works normally. The modification is successful.
