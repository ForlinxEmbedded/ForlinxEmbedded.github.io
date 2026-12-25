# OK3568 4.19.206 Forlinx Desktop 20.04 Modifying the Touch Configuration File

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.


## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 01/12/2023 | V1.0 | Initial release |

## Overview

This document mainly applies to the Forlinx OK3568-C platform running Linux 4.19.206. Other platforms may also use it as a reference, but differences exist between platforms; customers should make the necessary modifications for their own use.

## 1. Modifying the Touch Configuration File


**Touch applies to the `ft5x06` touch controller of the MIPI display**

File path: `/OK3568-linux-source/kernel/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi`

Modify the device tree and touch driver files:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-modifying-the-touch-configuration-file-en/d09_img001.png)


![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-modifying-the-touch-configuration-file-en/d09_img002.png)
