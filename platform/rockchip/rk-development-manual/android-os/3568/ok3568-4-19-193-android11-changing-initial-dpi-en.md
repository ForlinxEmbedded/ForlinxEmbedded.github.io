# OK3568 4.19.193 Android 11 Changing the Initial DPI

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 15/08/2025 | V1.0 | Initial release |

## Overview

This guide describes how to change the initial DPI.

## 1. Viewing and Changing the Screen Density via the Command Line

```shell
#Check the current screen density
console:/ # wm density
Physical density: 320
#Change the screen density
wm density 160
```

## 2. Changing the Initial Screen Density in the Source Code

After selecting a suitable density on the command line, modify the code under the `device` directory and assign the value to `ro.sf.lcd_density`.

```diff
diff --git a/rockchip/rk356x/ok3568_r/ok3568_r.mk b/rockchip/rk356x/ok3568_r/ok3568_r.mk
index 430af5d..66a2190 100644
--- a/rockchip/rk356x/ok3568_r/ok3568_r.mk
+++ b/rockchip/rk356x/ok3568_r/ok3568_r.mk
@@ -39,7 +39,7 @@ PRODUCT_AAPT_PREF_CONFIG := mdpi
 #
 ## add Rockchip properties
 #
-PRODUCT_PROPERTY_OVERRIDES += ro.sf.lcd_density=160
+PRODUCT_PROPERTY_OVERRIDES += ro.sf.lcd_density=320
 PRODUCT_PROPERTY_OVERRIDES += ro.wifi.sleep.power.down=true
 PRODUCT_PROPERTY_OVERRIDES += persist.wifi.sleep.delay.ms=0
 PRODUCT_PROPERTY_OVERRIDES += persist.bt.power.down=true
```
