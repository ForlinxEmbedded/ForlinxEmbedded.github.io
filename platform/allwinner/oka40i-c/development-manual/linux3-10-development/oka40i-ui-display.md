# OKA40i UI Display Application Note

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

## Overview

This document introduces UI display on the OKA40i-C development board; users can refer to it for operation.

## Changing the Boot Logo

Modify the `bootlogo.bmp` image in `lichee/tools/pack/chips/sun8iw11p1/configs/OKA40i_C`. The default is an 800x480 24-bit BMP logo.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-ui-display/1719456897295_32597be2_5465_4d86_9d1f_89e54544df75.png)

The steps are as follows:

Use a graphics program to resize the logo image to 1024x600 pixels with 24-bit depth. It is recommended to use a simple image and avoid color gradients, then save it as a BMP file.

Replace `bootlogo.bmp` in `lichee/tools/pack/chips/sun8iw11p1/configs/OKA40i_C` with the modified image, then repackage. (You can set up a shared folder on the virtual machine, drag the image into it, and replace the file.)

If the source code has already been compiled, run `./build.sh pack` to repackage the image and flash it to the board.
