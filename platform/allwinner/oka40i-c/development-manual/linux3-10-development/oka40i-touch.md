# OKA40i Touch Application Note

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKA40i-C platforms running Linux 3.10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 12/03/2021 | V1.0 | Initial Version |
| 10/10/2024 | V1.1 | Added the method for adapting a USB touch panel. |

## Overview

This document introduces touch functionality on the OKA40i-C development board; users can refer to it for operation.

## Touch Rotation

Users debugging their own display may need to adjust touch, sometimes involving touch rotation. Currently touch rotation is implemented by modifying parameters in the source code, or can be done through calibration.

Inspect `tools/pack/chips/sun8iw11p1/configs/OKA40i_C/sys_config1024x600.fex` in the source code.

Find the touch parameter section `[ctp]`; besides the driver, I2C configuration, and resolution configuration, there are three parameters used for touch flipping.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719456892382-595be67a-997b-448f-ae16-53a207e8845c.png)

```text
ctp_revert_x_flag   = 1			# xwhether the axis is rotated，1no rotation，0rotate
ctp_revert_y_flag   = 1			# ywhether the axis is rotated，1no rotation，0rotate
ctp_exchange_x_y_flag = 0		# whether to swap the x and y axes: 0 no swap, 1 swap
```

On our panel, this parameter has the effect that in landscape mode the length is the x-axis and the width is the y-axis: the x-axis is normal and the y-axis is flipped vertically.

When the x and y axes are not swapped, the axis behavior is as follows:

| ctp_revert_x_flag | 1 | 0 | 0 | 1 |
| --- | --- | --- | --- | --- |
| ctp_revert_y_flag | 1 | 1 | 0 | 0 |
| Flip Behavior | No Flip | Left-Right Flip | 180-Degree Flip | Up-Down Flip |

If the panel is flipped, correct it by modifying the parameters above.

If the x-axis and y-axis are swapped, i.e.:

```text
ctp_revert_x_flag   	= 1
ctp_revert_y_flag   	= 1
ctp_exchange_x_y_flag = 1
```

Then a horizontal swipe on the panel produces a vertical movement on the display, and likewise a vertical touch swipe produces a horizontal movement trajectory.

As shown in the figure, the blue box indicates the actual touch area, the dashed box indicates the displayed coordinate range, and the red and yellow lines indicate the axes. Touching along an axis: swiping horizontally along the red line appears as vertical movement along the red line, and swiping vertically along the yellow line appears as horizontal movement along the yellow line.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719471265240-7fa82bcf-d538-43e7-ba35-4a77bbe32043.png)

Thus you can adjust touch according to your panel needs, for example if the panel is mounted upside down or used in portrait orientation. Alternatively, use the calibration program to force the touch back to normal.

## Adapting a USB Touchpad

HID devices are human-interface devices used to control aspects of computer operation, such as USB mice, USB keyboards, USB joysticks, USB touchpads, USB trackballs, telephone dialing devices, VCR remote controls, and so on. The adaptation flow for a USB HID touch device is described below:

Run `make menuconfig ARCH=arm` in `linux-3.10` to open the configuration interface, search for `CONFIG_HID_MULTITOUCH`, and build it into the kernel.

![](https://cdn.nlark.com/yuque/0/2024/png/45415483/1728540561873-69f71425-e65a-4f46-a7c1-1057ddba5eeb.png)

Then search for `CONFIG_TOUCHSCREEN_USB_COMPOSITE` and build it into the kernel. Once selected, specific panel configuration options appear; configure according to your actual needs.

![](https://cdn.nlark.com/yuque/0/2024/png/45415483/1728540641814-6c2d7cb0-3aab-4a5e-b974-6e000c578e00.png)

![](https://cdn.nlark.com/yuque/0/2024/png/45415483/1728540656393-14655069-47d1-46e3-a92b-21e0ecd19e89.png)

After editing, save the config file and build and test the system. When a USB touchpad is connected, the system recognizes it and generates the corresponding input node.
