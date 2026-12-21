# OK3588 6.1.99 Android 14 Rotating the Display During Update OTA

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 28/02/2022 | V1.0 | Initial release |

## Overview

This guide describes how to rotate the icon displayed during an update OTA on the OK3588 Android 14 system.

## Method

The modification is shown below; the patch rotates by 270 degrees.

```shell
diff --git a/device/rockchip/rk3588/init.rk3588.rc b/device/rockchip/rk3588/init.rk3588.rc
index 1bda30caed..56523b54f3 100644
--- a/device/rockchip/rk3588/init.rk3588.rc
+++ b/device/rockchip/rk3588/init.rk3588.rc
@@ -81,3 +81,4 @@ on early-init
     write /sys/devices/system/cpu/cpufreq/policy4/scaling_governor performance
     write /sys/devices/system/cpu/cpufreq/policy6/scaling_governor performance
     write /sys/class/devfreq/dmc/governor performance
+    setprop ro.minui.default_rotation ROTATION_RIGHT
diff --git a/bootable/recovery/minui/graphics.cpp b/bootable/recovery/minui/graphics.cpp
index 8fc78591f3..7870f745f5 100644
--- a/bootable/recovery/minui/graphics.cpp
+++ b/bootable/recovery/minui/graphics.cpp
@@ -460,13 +460,13 @@ int gr_init(std::initializer_list<GraphicsBackend> backends) {
   std::string rotation_str =
       android::base::GetProperty("ro.minui.default_rotation", "ROTATION_NONE");
   if (rotation_str == "ROTATION_RIGHT") {
-    gr_rotate(GRRotation::RIGHT);
+    gr_rotate(GRRotation::LEFT);
   } else if (rotation_str == "ROTATION_DOWN") {
-    gr_rotate(GRRotation::DOWN);
+    gr_rotate(GRRotation::LEFT);
   } else if (rotation_str == "ROTATION_LEFT") {
     gr_rotate(GRRotation::LEFT);
   } else {  // "ROTATION_NONE" or unknown string
-    gr_rotate(GRRotation::NONE);
+    gr_rotate(GRRotation::LEFT);
   }
 
   if (gr_draw->pixel_bytes != 4) {
```

After applying the patch, run the following in the source directory.

```shell
source build/envsetup.sh
lunch ok3588_c-userdebug
make recoveryimage 
```

Finally, perform a full build to generate the image.
