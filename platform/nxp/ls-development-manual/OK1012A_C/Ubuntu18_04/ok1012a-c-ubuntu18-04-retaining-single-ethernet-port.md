# OK1012A-C Ubuntu 18.04 Retaining a Single Ethernet Port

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

## **1.1 Background**

The LS1012A integrates a hardware Packet Forwarding Engine (PFE) that provides high-performance Ethernet interfaces. The OK1012A-C development board has two Ethernet ports. If you want to configure only one PFE Ethernet port on the LS1012A, modifying only the `pfe` node in the device tree will not take effect, because the two PFE Ethernet ports are interdependent: with only one port configured, the kernel prints a PHY link failure message and network communication fails.

In this case, both the PFE driver and the `pfe` device node in the device tree must be modified. The following sections describe how to retain only the RGMII single Ethernet port and how to retain only the SGMII single Ethernet port.

## **1.2 Retaining the RGMII Single Ethernet Port**

1. Modify the device tree: in `ethernet@0`, change `<0X0>` of `fsl,pfe-phy-if-flags` to `<0x1>` to disable PFE for this port

Device tree path: `OK10xx-linux-fs/flexbuild/packages/linux/linux/arch/arm64/boot/dts/freescale/fsl-ls1012a-rdb.dts`. Starting with the R5 package, the device tree was renamed to `fsl-ok1012a-3508-c.dts`; modify the corresponding device tree according to your package version.

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1721984307172-af4cb1e9-8ae7-44e4-ab89-16c0cb66196d.png)

2. Modify the PFE driver as shown in the red box to remove the conditional check.

vim packages/linux/linux/drivers/staging/fsl_ppfe/pfe_eth.c

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1721984423996-9f9de2fb-ed29-4269-9a86-8b0879631697.png)

3. After the modifications, rebuild the full source code and replace the factory image for flashing.

## **1.3 Retaining the SGMII Single Ethernet Port**

1. Modify the device tree: in `ethernet@1`, change `<0X0>` of `fsl,pfe-phy-if-flags` to `<0x1>` to disable PFE for this port

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1721984472653-e11410d6-9e6d-4706-8b68-60c70fe22c62.png)

2. Modify the PFE driver as shown in the red box to remove the conditional check.

vim packages/linux/linux/drivers/staging/fsl_ppfe/pfe_eth.c

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1721984491574-204dd9eb-d733-4c19-9bf8-9e03771d86a1.png)

3. After the modifications, rebuild the full source code and replace the factory image for flashing and testing.
