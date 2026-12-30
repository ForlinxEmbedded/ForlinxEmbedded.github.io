# OKT153-S UART Interface Adaptation (Linux 5.10.198)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document applies to Forlinx ok153 platforms.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

## Overview

This document mainly applies to Forlinx T153 platforms running linux5.10.198. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## **1. Pin Multiplexing**

Open the device tree `device/config/chips/t153/configs/okt153_emmc/linux-5.10-origin/OKT153-S-Linux.dts`. Under the `&pio` node you can see the `uart5` pin configuration, which by default uses PJ0 and PJ1; the upper node is the normal mode and the lower node is the suspend mode.

![](https://cdn.nlark.com/yuque/0/2026/png/59458788/1785485177939-7fd8ce50-0dcd-439d-b971-85877556a7a6.png)

To multiplex UART5 to other pins, refer to the pin multiplexing table. For example, to multiplex it to PE5 and PE6, comment out and disable all functions using PE5 and PE6 in the device tree, then change the `uart5` pins to PE5 and PE6.

![](https://cdn.nlark.com/yuque/0/2026/png/59458788/1785485910299-585ada4e-5938-41ad-8db8-64c67f386370.png)

![](https://cdn.nlark.com/yuque/0/2026/png/59458788/1785486070150-39a64ac1-1b32-4e6f-b7eb-48ea35ce5c2d.png)

## **2. Calling the Interface**

When writing an application that uses `uart5`, you can call the node shown in the figure directly. To enable another UART, change `disabled` to `okay` under the desired node; the corresponding `ttyAS4` node will then be created under `/dev` on the board.

![](https://cdn.nlark.com/yuque/0/2026/png/59458788/1785486593276-65fe9cef-a45c-40a2-beba-c25cf40fd242.png)

![](https://cdn.nlark.com/yuque/0/2026/png/59458788/1785487349395-16ba3027-933f-4ba1-91ff-b3034b5124b2.png)

## 3. Test Method

After a full build and flashing to the board, the `ttyAS4` node appears, which corresponds to UART4.

![](https://cdn.nlark.com/yuque/0/2026/png/59458788/1785487389207-846edf4d-67ac-4e7a-a4af-560912a47f02.png)
