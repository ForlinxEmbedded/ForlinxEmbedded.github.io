# OKT507 Kernel Configuration (Linux Application Note)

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
| 13/03/2022 | V1.0 | Initial Version |

## Overview

This document introduces kernel configuration on the OKT507-C development board; users can refer to it for operation.

## I. menuconfig Configuration Method

- Note:

Before configuring, back up the file `OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/configs/sun50iw9p1smp_longan_defconfig` in advance.

To use menuconfig for graphical configuration, follow these steps:

1. First refer to the Build Manual to install the build environment and source code, and perform a full build of the factory source code;

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719969318239-e0f53737-3dfd-439e-95e2-7e6397b0902e.png)

1. After the full build succeeds, a hidden `.config` file is generated in `OKT507-linux-sdk/kernel/linux-4.9`; view it with `# ls -a`. (At this point `.config` is generated during compilation by loading the factory kernel configuration file `sun50iw9p1smp_longan_defconfig` from `OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/configs/`.)

2. Next, use menuconfig for graphical configuration.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719969318522-1de5185d-e356-479c-83ce-811b4809180f.png)

1. Configuring USB Modem (CDC ACM) support is used as an example:

Select Device Drivers

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719969318784-ed7ea6ac-d756-43e3-b200-3bdb7647fac0.png)

Press Enter to enter the next directory level.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719969319135-2a9ddeb6-4798-44ce-8d9f-7e9e91db4424.png)

Press the spacebar to change the icon in the brackets. Select USB support and press the spacebar to enter the next directory level.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719969319486-b42bcbca-0145-46a6-ad98-a7a69728977a.png)

Find USB Modem (CDC ACM) support and set the icon in its brackets to `[*]`.

1. Select save to save the file as `.config`.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719969319820-1aceccbf-7ccb-4e4e-bde1-83a7b948d084.png)

1. Back up `.config` as `sun50iw9p1smp_longan_defconfig`, copy it to `OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/configs/` to replace the original file of the same name. The `sun50iw9p1smp_longan_defconfig` is now your custom configuration file.
