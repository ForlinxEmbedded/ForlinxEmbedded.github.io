# OKMX8MP Linux 5.4.70 Supporting Dual MIPI-CSI OV5645 Cameras

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

> **Note:** Verified on the OKMX8MP platform. Other platforms and systems may refer to it and make adjustments as needed.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 06/01/2025 | V1.0 | Initial Version |

## Overview

This document describes how to support two OV5645 cameras on the OKMX8MP Linux 5.4.70 system.

> **Note:** Customers need to design their own carrier board and modify the hardware to change the original MIPI_CSI1 interface to an OV5645 interface. This document only describes the software adaptation method.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/interface-usage/okmx8mp-linux5-4-70-dual-mipi-csi-ov5645-camera/1719453024344_1b2ee60e_bc47_463e_959f_ca3bec179818.jpeg)

To use two OV5645 cameras simultaneously, connect the devices to different I2C buses and modify the device tree according to the actual wiring. The original MIPI-CSI OV5645 camera is attached to I2C2. The new `mipi_csi` node can be written by following the existing device tree configuration. This document takes connecting the new device to I2C3 as an example. The device tree path is `OK8MP-linux-sdk/OK8MP-linux-kernel/arch/arm64/boot/dts/freescale/OK8MP-C.dts`.

1. Comment out everything related to Basler:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/interface-usage/okmx8mp-linux5-4-70-dual-mipi-csi-ov5645-camera/1719453024668_d12ea908_18cc_43ab_aee4_35fb6d666fb5.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/interface-usage/okmx8mp-linux5-4-70-dual-mipi-csi-ov5645-camera/1719453024873_c6cd55e0_b815_4c81_8b08_ded1649ffeaa.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/interface-usage/okmx8mp-linux5-4-70-dual-mipi-csi-ov5645-camera/1719453025063_e57e9c62_2a87_4c70_9a7c_f19151cffca5.png)

2. Attach the new OV5645 device driver under I2C3:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/interface-usage/okmx8mp-linux5-4-70-dual-mipi-csi-ov5645-camera/1719453025272_7723a3a3_aade_4b3c_b0eb_a56693f1156b.png)

3. Add the enable and reset pins, multiplexing them according to the actual wiring:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/interface-usage/okmx8mp-linux5-4-70-dual-mipi-csi-ov5645-camera/1719453025510_d68bff88_61f4_406e_a719_b3f7e74c5dfb.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/interface-usage/okmx8mp-linux5-4-70-dual-mipi-csi-ov5645-camera/1719453025734_bc215c73_18f6_407c_83f1_50542aad68c0.png)

4. Link the OV5645 under the `mipi_csi0` node:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/interface-usage/okmx8mp-linux5-4-70-dual-mipi-csi-ov5645-camera/1719453025984_0ed71fc6_6f63_4e8b_a43d_5f3a088cad16.png)

5. Enable the ISI for `csi0`:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/interface-usage/okmx8mp-linux5-4-70-dual-mipi-csi-ov5645-camera/1719453026176_4d9813bf_cc73_4b0f_bd9c_f8bb7cd1a05f.png)

6. Save the modifications, rebuild, and flash the newly built image.
