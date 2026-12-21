# OK3588S2 6.1.118 Android 14 Incomplete App Display

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 31/03/2026 | V1.0 | Initial release |

## Overview

This guide resolves the issue where an app is not fully displayed on the screen due to screen density.

## 1. Introduction

On the 3588S2, some resolutions have a probability that an app is not displayed completely, with white or black backgrounds on both sides, as shown below.

![Incomplete app display with white or black borders](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3588/ok3588s2-6-1-118-android14-incomplete-app-display-61118-en/1774940386386_46e5ee1e_9c09_402a_9187_1d7c307a0419.png)

For example, there are white borders on both sides and it does not adapt automatically.

## 2. Cause

The Android 14 SDK for the 3588S2 adds a default screen density of 167. With non-standard resolutions, the display may not adapt to the entire display terminal.

## 3. Temporary Verification Method

```plain
ok3588s2_c:/ # wm density 167 You can change the DPI scaling ratio and select a suitable value.
```

## 4. Modification Method

The adjusted screen density applies to screens of this resolution; after fixing it, screens of other resolutions need separate adjustment. For this resolution, it can be fixed into the SDK.

```plain
PRODUCT_PROPERTY_OVERRIDES += \  
    ro.sf.lcd_density=167
```

The 3588S2 SDK is configured with `ro.sf.lcd_density=160` by default, so some resolutions cannot display fully. You can use the following command to adjust and select a suitable value to add to the following source file:

`device/rockchip/rk3588/ok3588s2_c/ok3588s2_c.mk`

```plain
#
## add Rockchip properties
#
PRODUCT_PROPERTY_OVERRIDES += ro.sf.lcd_density=160
PRODUCT_PROPERTY_OVERRIDES += ro.wifi.sleep.power.down=true
PRODUCT_PROPERTY_OVERRIDES += persist.wifi.sleep.delay.ms=0
PRODUCT_PROPERTY_OVERRIDES += persist.bt.power.down=true
PRODUCT_PROPERTY_OVERRIDES += vendor.hwc.device.primary=DSI
PRODUCT_PROPERTY_OVERRIDES += vendor.hwc.device.extend=HDMI-A,eDP
```
