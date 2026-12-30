# OKT507 Camera Usage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKT507-C platforms running Linux 4.9.170. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 27/10/2022 | V1.0 | Initial Version |
| 26/02/2024 | V1.1 | Updated the instructions for configuring the TP2584M camera. |

## Overview

This document introduces the camera interface on the OKT507-C development board; users can refer to it for operation.

## I. AHD Camera 1080p Support

- Note:

- This method is not compatible with the 720p configuration.

### 1. Modifying the Driver

#### 1) Replacing the Driver File

Replace `tp2854_mipi.c` in this path.

OKT507-linux-sdk/kernel/linux-4.9/drivers/media/platform/sunxi-vin/modules/sensor/

#### 2) Modifying the Device Tree File

Open the device tree file `OKT507-C-Linux.dts` under `OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi`:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-camera/1728436597946_f1fc984a_6708_4871_ac55_d3fc71ca01b1.png)

Uncomment this line.

#### 3) Modifying the Makefile

Open the `Makefile` in this path:

OKT507-linux-sdk/kernel/linux-4.9/drivers/media/platform/sunxi-vin/modules/sensor

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-camera/1728436598277_1c9d3c0a_0ab0_4ecf_9089_4c8829d11214.png) Uncomment this line.

### 2. Replacing the Test Application

Replace `mult_video_display.cpp` in this path.

OKT507-linux-sdk/platform/framework/auto/cmd_demo/csitest

After completing all the above changes, rebuild and package the source tree.

For the test method, refer to [section 5.3 of the User Manual](https://forlinx-book.yuque.com/pxh4d1/ngtapw/pprsldw531eegtrz#DdqdY).

## Attachments
