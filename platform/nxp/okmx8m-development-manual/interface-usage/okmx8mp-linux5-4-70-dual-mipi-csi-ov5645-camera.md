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

> **Note:** Customers need to design their own baseboard and modify the hardware to change the original MIPI_CSI1 interface to an OV5645 interface. This document only describes the software adaptation method.

![](https://cdn.nlark.com/yuque/0/2024/jpeg/27181473/1719453024344-1b2ee60e-bc47-463e-959f-ca3bec179818.jpeg)

To use two OV5645 cameras simultaneously, connect the devices to different I2C buses and modify the device tree according to the actual wiring. The original MIPI-CSI OV5645 camera is attached to I2C2. The new `mipi_csi` node can be written by following the existing device tree configuration. This document takes connecting the new device to I2C3 as an example. The device tree path is `OK8MP-linux-sdk/OK8MP-linux-kernel/arch/arm64/boot/dts/freescale/OK8MP-C.dts`.

1. Comment out everything related to Basler:

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719453024668-d12ea908-18cc-43ab-aee4-35fb6d666fb5.png)

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719453024873-c6cd55e0-b815-4c81-8b08-ded1649ffeaa.png)

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719453025063-e57e9c62-2a87-4c70-9a7c-f19151cffca5.png)

2. Attach the new OV5645 device driver under I2C3:

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719453025272-7723a3a3-aade-4b3c-b0eb-a56693f1156b.png)

3. Add the enable and reset pins, multiplexing them according to the actual wiring:

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719453025510-d68bff88-61f4-406e-a719-b3f7e74c5dfb.png)

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719453025734-bc215c73-18f6-407c-83f1-50542aad68c0.png)

4. Link the OV5645 under the `mipi_csi0` node:

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719453025984-0ed71fc6-6f63-4e8b-a43d-5f3a088cad16.png)

5. Enable the ISI for `csi0`:

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719453026176-4d9813bf-cc73-4b0f-bd9c-f8bb7cd1a05f.png)

6. Save the modifications, rebuild, and flash the newly built image.
