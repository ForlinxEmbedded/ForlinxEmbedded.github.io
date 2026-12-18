# OK3568 4.19.193 Android 11 Setting the Default Screen Rotation Angle (Not for Multi-screen)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

Symptom: some customers only want to set the default screen rotation angle without adding a UI. If you only want to set the default angle, refer to the following patch.

If the screen does not fill the display after rotation, disable the other VP interfaces and keep only the VP interface required by your screen (for example, to rotate only the MIPI screen, turn off HDMI).

```diff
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
```
