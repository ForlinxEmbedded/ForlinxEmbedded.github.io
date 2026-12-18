# OK3568 4.19.193 Android 11 Setting the Default Display and Touch Rotation Angle (Not for Multi-screen)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/12/2025 | V1.0 | Initial release |

## Overview

This guide describes how to set the default display/touch rotation angle.

Symptom: some customers only want to set the default screen rotation angle without adding a UI, and want touch to rotate with the display. To set only the default angle, refer to the following patch.

If the screen does not fill the display after rotation, disable the other VP interfaces and keep only the VP interface required by your screen (for example, to rotate only the MIPI screen, turn off HDMI).

```diff
#Rotate display
diff --git a/rockchip/rk356x/BoardConfig.mk b/rockchip/rk356x/BoardConfig.mk
index e2773c1..68dcf62 100644
--- a/rockchip/rk356x/BoardConfig.mk
+++ b/rockchip/rk356x/BoardConfig.mk
@@ -26,7 +26,7 @@ PRODUCT_KERNEL_DTS ?= rk3568-evb1-ddr4-v10
 PRODUCT_KERNEL_CONFIG ?= rockchip_defconfig

 # BOARD_AVB_ENABLE := true
-SF_PRIMARY_DISPLAY_ORIENTATION := 0
+SF_PRIMARY_DISPLAY_ORIENTATION := 90

 # Disable emulator for "make dist" until there is a 64-bit qemu kernel
 BUILD_EMULATOR := false

#Rotate touch
diff --git a/frameworks/native/services/inputflinger/reader/mapper/TouchInputMapper.cpp b/frameworks/native/services/inputflinger/reader/mapper/TouchInputMapper.cpp
index 99a572a5fd..5f5f207bdf 100644
--- a/frameworks/native/services/inputflinger/reader/mapper/TouchInputMapper.cpp
+++ b/frameworks/native/services/inputflinger/reader/mapper/TouchInputMapper.cpp
@@ -22,6 +22,7 @@
 #include "CursorScrollAccumulator.h"
 #include "TouchButtonAccumulator.h"
 #include "TouchCursorInputMapperCommon.h"
+#include <cutils/properties.h>

 namespace android {

@@ -668,6 +669,22 @@ void TouchInputMapper::configureSurface(nsecs_t when, bool* outResetNeeded) {
     if (viewportChanged) {
         mViewport = *newViewport;

+       viewportChanged = true;
+
+       char property_data[128];
+       property_get("ro.surface_flinger.primary_display_orientation", property_data, NULL);
+       ALOGI("ok3568 property_data:%s..",property_data);
+
+       if(strstr(property_data,"ORIENTATION_0")){
+               mViewport.orientation = mViewport.orientation + DISPLAY_ORIENTATION_0;
+       }else if(strstr(property_data,"ORIENTATION_90")){
+               mViewport.orientation = mViewport.orientation + DISPLAY_ORIENTATION_90;
+       }else if(strstr(property_data,"ORIENTATION_180")){
+               mViewport.orientation = mViewport.orientation + DISPLAY_ORIENTATION_180;
+       }else if(strstr(property_data,"ORIENTATION_270")){
+               mViewport.orientation = mViewport.orientation + DISPLAY_ORIENTATION_270;
+       }
+
         if (mDeviceMode == DEVICE_MODE_DIRECT || mDeviceMode == DEVICE_MODE_POINTER) {
             // Convert rotated viewport to natural surface coordinates.
             int32_t naturalLogicalWidth, naturalLogicalHeight;

```
