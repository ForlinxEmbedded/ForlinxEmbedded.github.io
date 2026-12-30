# OKT507 Changing the Default Desktop Display (Forlinx Desktop Application Note)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKT507-C platforms running Forlinx Desktop 18.04. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 27/06/2022 | V1.0 | Initial Version |
| 27/06/2023 | V1.1 | Added the method for updating the logo online. |

## Overview

This document introduces how to change the default desktop display on the OKT507-C development board; users can refer to it for operation.

## I. Changing the Logo in the Source Code

To change the boot logo, simply replace the corresponding file.

OKT507-linux-sdk/device/config/chips/t507/boot-resource/boot-resource/bootlogo.bmp

If the logo is smaller than the screen, the remaining area is filled with a black background. To avoid image scaling distortion or black borders, choose a logo image with the same dimensions as the screen, or modify the device tree to set the background fill color.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-change-default-desktop-forlinx-desktop/1719969878019_41003cc5_09ed_4cc6_b810_cd548c53c4ee.png)

After replacing the boot logo, rebuild the kernel and flash `t507_linux_okt507_uart0.img`.

Note: The logo dimensions must not exceed the `fbX_width` and `fbX_height` property values in the device tree.

## II. Changing the Logo Online

1. Create a folder named `boot-resource` under `/root`, as shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-change-default-desktop-forlinx-desktop/1719969878407_e0463de0_245d_440e_9926_380355e1eb61.png)

2. `mmcblk0p1` is the boot resource partition where the boot logo is stored, so mount this partition, as shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-change-default-desktop-forlinx-desktop/1719969878633_3f6fefa8_0a28_4587_bcd4_e5abf376b5e8.png)

The figure above shows the location of the logo after mounting the partition. Replace this BMP image, run `sync`, and reboot the development board.

Note: the BMP image must be named `bootlogo.bmp`.
