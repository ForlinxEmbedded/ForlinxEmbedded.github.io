# OKMX6ULx Linux 4.1.15 Display Usage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Linux 4.1.15 operating system on the Forlinx OKMX6ULL platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/02/2022 | V1.0 | Initial Version |

## Overview

This document describes how to use the display interface on the OKMX6ULL-S development board. Users can follow this document to perform the operations.

## 1. Adjusting the LCD Resolution

1. Adjust LCD parameters in the kernel

Note: Because the default display resolution is 1024x600, the 1024x600 structure is modified here.

1. Change the 7-inch 1024x600 panel to 320x240 resolution.

This document involves pin multiplexing and requires device tree modification. Refer to [Kernel and Device Tree Modification](https://forlinx-book.yuque.com/okypkp/okmx6ull-s/mnpbcfqz3qd0aehm) to confirm the device tree in use.

Find `display0`: you can see the 1024x600 resolution.

![](https://cdn.nlark.com/yuque/0/2024/png/22794272/1722043209965-aee5090c-08ae-41b3-8dea-5a7ba621fec2.png)

2. Refer to the parameters in the panel datasheet

![](https://cdn.nlark.com/yuque/0/2024/png/22794272/1722043210257-02c371f1-e4ec-4eb3-97e6-7c4a8c7e6e21.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22794272/1722043210487-0536dec4-c58e-4025-8920-677cdb226236.png)

3. Modify the display parameters in the device tree

   Here `clock-frequency = fframe * (hfront + hback + hsync + xres) * (vfront + vback + vsync + yres)`, where `fframe = 60`.

![](https://cdn.nlark.com/yuque/0/2024/png/22794272/1722043210692-6a4dfce5-4e58-40fb-8a9f-1eb34dbbdf20.png)

4. Compile the DTB file: refer to the Compilation Manual, compile the device tree to generate a new DTB, replace the device tree file of the same name in the flashing tool, and reflash. You will see an abnormal display during the U-Boot stage and a normal display during the kernel stage.
5. If the screen flickers, adjust the clock or check the hardware.

![](https://cdn.nlark.com/yuque/0/2024/png/22794272/1722043210898-c03be39d-6e1e-4f09-aaeb-a5335475ef1b.png)

Alternatively, if the display is not centered, adjust the following parameters:

![](https://cdn.nlark.com/yuque/0/2024/png/22794272/1722043211167-c192cbc9-ff7e-4667-bf4a-f79bec57375d.png)

1. Adjust LCD parameters in U-Boot

**Note:** U-Boot source code is not open source; this section can be skipped.

(1) Modify `board/freescale/mx6ullevk/mx6ullevk.c`:

the display parameters in the `struct display_info_t const displays[]` function

modify them as follows:

where `pixclock = 1012 / clock_frequency`.

![](https://cdn.nlark.com/yuque/0/2024/png/22794272/1722043211384-d87eeb04-2bcb-4510-a5e9-9d949a437886.png)

2. Modify the default display parameters

```text
vim include/configs/mx6ullevk.h
```

Modify the `panel` value as follows:

![](https://cdn.nlark.com/yuque/0/2024/png/22794272/1722043211613-328ce45c-311e-4ba2-bf9a-8802042e7e03.png)

3. Compile to generate `u-boot.imx` and replace the U-Boot for the corresponding SoM in the flashing tool (since U-Boot source code is not open source, contact Forlinx sales if modification is required).
4. If the display is off-center, adjust the parameters. For flickering, check the clock or hardware.

## 2. LCD-to-LVDS Module

![](https://cdn.nlark.com/yuque/0/2024/jpeg/22794272/1722043190883-545503d4-2be7-4c3e-a6e8-7416de518b62.jpeg)

Power on and the display works normally with touch support. Contact sales if needed.
