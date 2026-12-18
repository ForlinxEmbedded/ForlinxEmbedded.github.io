# OK3568 4.19.193 Android 11 Fixing the HDMI Hot-Plug Issue

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 26/02/2022 | V1.0 | Initial release |

## 1. Reproducing the Issue

The RGA and HWC versions in the default standard version are as follows; this HWC version does not support hot-plugging. The following are the commands to query the HWC and RGA versions.

```shell
console:/ # getprop |grep HWC
[vendor.ghwc.version]: [HWC2-1.1.169]

130|console:/ # strings vendor/lib64/librga.so |grep rga_api |grep version
rga_api version 1.3.0_[3] (4498599 build: 2022-02-26 03:44:47 base: rk3568_r)
```

After upgrading both HWC and RGA to newer versions, the issue no longer occurs. At the same time, after upgrading, dual 8-channel LVDS display is supported.

```shell
 [vendor.ghwc.version]: [HWC2-1.5.178]  
 rga_api version 1.9.3_[2]
```

**However, this immediately introduces a problem: when an HDMI screen is switched to a portrait screen and video is played, the screen freezes (reproducible by playing a video in the gallery); it cannot be reproduced in landscape mode.**

```shell
am start -a android.intent.action.VIEW -d file:///sdcard/DCIM/input_video.mp4 -t video/* -n com.android.gallery3d/com.android.gallery3d.app.MovieActivity
```

This issue is currently unresolved. After testing, upgrading only the RGA version did not reproduce it, so the cause is still located in HWC.

## 2. Solution

Therefore, we can only roll back to older versions of the HWC and RGA libraries to fix it.

Code path: `hardware/rockchip/hwcomposer/drmhwc2/drmhwctwo.cpp`

```diff
diff --git a/rockchip/hwcomposer/drmhwc2/drmhwctwo.cpp b/rockchip/hwcomposer/drmhwc2/drmhwctwo.cpp
index 85a5ce6..335bda3 100755
--- a/rockchip/hwcomposer/drmhwc2/drmhwctwo.cpp
+++ b/rockchip/hwcomposer/drmhwc2/drmhwctwo.cpp
@@ -2109,7 +2109,7 @@ void DrmHwcTwo::HandleDisplayHotplug(hwc2_display_t displayid, int state) {
       return;
   }
 
-  if(displayid == HWC_DISPLAY_PRIMARY)
+  if(displayid == HWC_DISPLAY_PRIMARY && state == HWC2_CONNECTION_DISCONNECTED)
     return;
 
   auto hotplug = reinterpret_cast<HWC2_PFN_HOTPLUG>(cb->second.func);
```

With a single HDMI screen, HDMI is easily configured as primary, so the plug-in event cannot be reported to `surfaceflinger` on the Android side, and Android does not call `SetPowerMode` through binder to enable the screen.
