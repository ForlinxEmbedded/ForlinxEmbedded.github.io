# OK104xA Ubuntu 18.04 Modifying CPU Junction Temperature

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Forlinx **LS1043 and LS1046** platforms. Other platforms may also reference it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 11/03/2022 | V1.0 | Initial Version |

## 1. Modifying the CPU Junction Temperature on OK1046A

The CPU junction temperature of OK1046A-C3 is set to 105 °C by default, which meets customers' high- and low-temperature test requirements. To change the CPU junction temperature, modify the configuration file below.

**The CPU junction temperature is defined in the kernel device tree. Device tree path:**

**OK10xx-linux-fs/flexbuild/packages/linux/linux/arch/arm64/boot/dts/freescale/fsl-ls1046a.dtsi**

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1721981862335-519777f9-de39-4c31-bbfa-cee92981068b.png)

## 2. Modifying the CPU Junction Temperature on OK1043A

The CPU junction temperature of OK1043A-C3 is set to 105 °C by default, which meets customers' high- and low-temperature test requirements. To change the CPU junction temperature, modify the configuration file below.

The CPU junction temperature is defined in the kernel device tree. Device tree path:

OK10xx-linux-fs/flexbuild/packages/linux/linux/arch/arm64/boot/dts/freescale/fsl-ls1043a.dtsi

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1721981808775-ad4ec161-58fd-4081-bfb4-4e37057887eb.png)
