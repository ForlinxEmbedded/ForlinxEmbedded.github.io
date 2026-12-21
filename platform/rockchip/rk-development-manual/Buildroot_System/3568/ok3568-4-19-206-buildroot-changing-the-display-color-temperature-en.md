# OK3568 4.19.206 Buildroot Changing the Display Color Temperature

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## Display Color Temperature Adjustment

Modify the default values in the driver file kernel/drivers/gpu/drm/rockchip/rockchip_drm_drv.c:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Display_Color_Temperature_Adjustment/1719646695507_6c2a36dd_3fa4_4b60_aa30_04ad58eb3a15.png)

hue corresponds to color tone

saturation corresponds to saturation

contrast corresponds to contrast

brightness corresponds to brightness

You can use the modetest command in the terminal to test appropriate values:

1. Check the display ID

For example, if an LVDS display is connected, its ID may be 152.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Display_Color_Temperature_Adjustment/1719646695682_fa62a025_f659_4dd1_ae03_386b36a3d26e.png)

2. Adjust parameters via command

modetest -M rockchip -a -w 152:hue:0

modetest -M rockchip -a -w 152:hue:100

modetest -M rockchip -a -w 152:hue:50

Use the following commands to test and observe changes in screen color temperature:

**Note:** 

**hue corresponds to color tone；**

**saturation corresponds to saturation；**

**contrast corresponds to contrast；**

**brightness corresponds to brightness.**
