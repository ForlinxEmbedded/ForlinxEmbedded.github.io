# OK3588 5.10.66 Android 12 Removing Black Borders on the Secondary Display

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 30/08/2025 | V1.0 | Initial release |

## Overview

This guide describes how to fix black borders on the secondary display in the OK3588 Android system, caused by the secondary display image being scaled according to the primary display's aspect ratio during multi-display mirroring.

## Requirement Background

With the OK3588 Android system and multi-display mirroring, a 1024x600 (aspect ratio 1.7067) MIPI screen is the primary display and a 1080p (aspect ratio 1.7778) HDMI screen is the secondary display. Because the aspect ratios differ, the secondary display image is scaled according to the primary display's aspect ratio, resulting in black borders.

Black border phenomenon:
![Black borders](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3588/ok3588-5-10-66-android12-removing-black-borders-secondary-display-en/1756548360130_55b38851_ad81_4db3_98f0_b5ec7bda9a30.png)

## Modification Method

Log in to the OK3588 Android command-line terminal through ADB or another debugging tool and run the following command to set the `persist.sys.rotation.efull` property. When set to `true`, the image is stretched to fill the whole screen.

```shell
setprop persist.sys.rotation.efull true
```

After setting, reboot and observe whether the black borders on the secondary display are fixed.

No black borders:
![No black borders](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3588/ok3588-5-10-66-android12-removing-black-borders-secondary-display-en/1756549153704_e53ce477_e75d_4bec_8c96_56ba01f2443a.png)

After confirming the modification works, in the source SDK directory, modify the file at the following path and rebuild:

> `device/rockchip/rk3588/ok3588_c/ok3588_c.mk`

```diff
--- a/device/rockchip/rk3588/ok3588_c/ok3588_c.mk
+++ b/device/rockchip/rk3588/ok3588_c/ok3588_c.mk
@@ -44,6 +44,7 @@ PRODUCT_PROPERTY_OVERRIDES += persist.wifi.sleep.delay.ms=0
 PRODUCT_PROPERTY_OVERRIDES += persist.bt.power.down=true
 PRODUCT_PROPERTY_OVERRIDES += vendor.hwc.device.primary=DSI
 PRODUCT_PROPERTY_OVERRIDES += vendor.hwc.device.extend=HDMI-A,eDP
+PRODUCT_PROPERTY_OVERRIDES += persist.sys.rotation.efull=true

 PRODUCT_SYSTEM_DEFAULT_PROPERTIES += \
        persist.sys.timezone=Asia/Shanghai \
```
