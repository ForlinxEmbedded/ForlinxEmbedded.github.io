# OKMX8MP Linux 5.4.70 Configuring UART4 as a General-Purpose Serial Port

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

This document describes how to change UART4 into a general-purpose serial port on the OKMX8MP Linux 5.4.70 system. By default, UART4 is used as the M-core debug port.

## 1.1 Adding the UART4 Node

1. Open the device tree file:

```plain
forlinx@ubuntu:~/imx8mp/OK8MP-linux-sdk$ vi OK8MP-linux-kernel/arch/arm64/boot/dts/freescale/OK8MP-C.dts
```

2. Add UART4 by following the UART3 configuration:

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719391489375-6fddadc8-8bf2-4eca-b8a9-f294a750ebd2.png)

3. Add the pin configuration for UART4:

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719391489549-aeb8a10e-ef54-4ec1-b46c-2c732440281a.png)

4. After completing the modifications, build and flash the image, then boot the board. The UART4 device node **`ttymxc3`** will be created under `/dev/`.

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719391489736-ad20e73f-2d2d-4f36-8501-cb61688e47c2.png)

## 1.2 Serial Port Test

On the i.MX8MP, both UART4 and UART2 are routed to the same Type-C port, so verification can be performed from a PC using the SerialTool utility:

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719391489945-924958d2-6b20-4dec-8b2c-168410654f6e.png)

![](https://cdn.nlark.com/yuque/0/2024/png/27181473/1719392550744-818d5e4d-3eb8-4b17-9c10-89a77b833adc.png)
