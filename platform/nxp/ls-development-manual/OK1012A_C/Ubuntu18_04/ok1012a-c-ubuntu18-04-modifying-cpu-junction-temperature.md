# OK1012A-C Ubuntu 18.04 Modifying CPU Junction Temperature

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Forlinx LS1012 platform. Other platforms may also reference it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 19/03/2024 | V1.0 | Initial Version |

The CPU junction temperature of OK1012A-C is set to 105 °C by default, which meets customers' high- and low-temperature test requirements. To change the CPU junction temperature, modify the configuration file below.

The CPU junction temperature is defined in the kernel device tree. Device tree path:

OK10xx-linux-fs/flexbuild/packages/linux/linux/arch/arm64/boot/dts/freescale/fsl-ls1012a.dtsi;

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1012A_C/Ubuntu18_04/ok1012a-c-ubuntu18-04-modifying-cpu-junction-temperature/1721984132791_18aacf5b_f5a2_4e97_9d30_92beddfa47d9.png)
