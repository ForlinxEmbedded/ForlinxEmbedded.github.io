# OKT153-S Touch Interface (Linux 5.10.198)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKT153-C platforms running Linux 5.10.198. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

## Overview

This chapter describes touch debugging on the t153-S.

## Capacitive Touch Rotation

When debugging your own display you may also need to debug touch, which sometimes involves rotating the touch coordinates. Currently, touch rotation is implemented by modifying parameters in the source tree.

Taking the eMMC version as an example, check `device/config/chips/t153/configs/okt153_emmc/linux-5.10-origin/OKT153-S-Linux.dts` in the source tree:

Find the touch chip registration information. You will see three touch chips registered under `twi3`, including driver calls, pin configuration, and touch range/resolution settings, for example:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-touch-interface-linux5-10-198/1782201690390_0fd9ab6c_950d_4a82_ad51_78bf34cd38f9.png)

Three of these parameters are used for touch flipping:

`touchscreen-inverted-x;`: whether to invert the X axis; adding this line enables inversion.

`touchscreen-inverted-y;`: whether to invert the Y axis; adding this line enables inversion.

`touchscreen-swapped-x-y;`: whether to swap the X and Y axes; adding this line enables swapping.

You can make simple judgments by inspecting touch coordinates. Normally, the horizontal coordinate is the X axis, increasing from left to right, and the vertical coordinate is the Y axis, increasing from top to bottom.

If, when sliding from left to right on a screen, the reported trajectory coordinates decrease, add or remove the `touchscreen-inverted-x;` parameter.

If, when sliding from top to bottom on a screen, the reported trajectory coordinates decrease, add or remove the `touchscreen-inverted-y;` parameter.

If sliding horizontally changes the reported Y coordinate, or sliding vertically changes the reported X coordinate, add or remove the `touchscreen-swapped-x-y;` parameter.

For example, in the figure below, the blue box shows the actual touch area, the dashed box shows the reported coordinate area, and the red and yellow lines are the central axes. If you touch along the central axis, sliding horizontally along the red line is reported as vertical motion along the red line, and sliding vertically along the yellow line is reported as horizontal motion along the yellow line, indicating that the X and Y axes are swapped.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-touch-interface-linux5-10-198/1782201930675_09f9c491_4a24_4cbc_aec4_3c9bafed860b.png)

**Note:** touch coordinates can be read with the `evtest` tool. Run `evtest`, select the event number corresponding to the touch device, and read the touch coordinates. A Qt demo for viewing the touch trajectory is also provided to help observe the difference between the actual touch point and the reported position.

## Capacitive Touch Range

When debugging touch on your own display, you may encounter an incorrect touch range. Currently the touch range is implemented by modifying parameters in the source tree; it can also be adjusted through calibration.

We modified touch rotation in the previous chapter. The device tree also contains touch range parameters: `touchscreen-size-x` and `touchscreen-size-y`, which set the X/Y resolution of the touch area. These parameters specify the touch panel dimensions, not the display resolution. For example, we have two 7-inch LCD panels, one 1024x600 and one 800x480; their display resolutions differ, but the panel size is the same, so both have a touch range resolution of 800x480.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-touch-interface-linux5-10-198/1782207585047_18771b7c_e55e_4b90_a1be_2f9a0d497c3a.png)

You can touch the screen and observe where touch takes effect to judge whether the touch range is correct. For example, use the `touch` program from the previous attachment to view the touch trajectory while sliding your finger from left to right and check how the offset changes. If the offset grows increasingly to the left, the configured value is too large; conversely, if it grows increasingly to the right, the configured value is too small.

Modify the parameters based on the actual specifications of your panel directly in the device tree. Open `kernel/linux-5.4/arch/arm/boot/dts/OK113I-C-Common.dtsi`, search for `twi3` to find the touch chip registration and its touch coordinate range parameters, then modify them accordingly. When tuning, first try the resolution given in the touch panel datasheet or common standard resolutions such as 1280x800, 1024x600, and 800x480; try other values if those do not work.

After modifying the parameters, rebuild the kernel to generate an image and flash it for testing.
