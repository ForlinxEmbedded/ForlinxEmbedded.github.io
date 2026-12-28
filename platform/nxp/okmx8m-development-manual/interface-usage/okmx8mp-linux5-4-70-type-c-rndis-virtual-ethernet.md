# OKMX8MP Linux 5.4.70 Type-C RNDIS Virtual Ethernet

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

This document describes how to use RNDIS on the OKMX8MP Linux 5.4.70 system.

## 1. Loading the Driver on the Development Board

In the default image, the RNDIS driver is built as a loadable module, so it must be loaded manually after power-on:

```plain
root@OK8MP:~# insmod /lib/modules/5.4.70-2.3.0-g97f524a73/kernel/drivers/usb/gadget/legacy/g_ether.ko
```

![](https://cdn.nlark.com/yuque/0/2024/png/43555360/1727573113132-35908475-9873-4b19-bfe2-ce2cbd5944f4.png)

At this point, a new USB serial device appears in Windows Device Manager, indicating that the RNDIS driver is not yet installed on the PC.

![](https://cdn.nlark.com/yuque/0/2024/png/43555360/1727573183287-892749bd-9537-4b05-8d3e-577fc7195a63.png)

## 2. Installing the RNDIS Driver on the PC

Windows driver: [Download](https://dl.sipeed.com/fileList/MaixSense/Drivers/Ethernet_RNDIS_drivers_20220808.zip)

To install the driver:

Select the corresponding device in Device Manager, right-click **Properties** -> **Driver** -> **Update Driver**.

![](https://cdn.nlark.com/yuque/0/2024/png/43555360/1727590612028-1c11b508-8646-419b-9e2f-e879cc2038e8.png)

Select the extracted driver files. After installation, the result is as follows:

![](https://cdn.nlark.com/yuque/0/2024/png/43555360/1727590980306-8674f6d1-15d0-42a8-b170-887907ad0b49.png)

A new network device appears under Network Adapters in Device Manager.

![](https://cdn.nlark.com/yuque/0/2024/png/43555360/1727591025776-bb97dd7a-b962-4aa0-bcb7-132822778822.png)

![](https://cdn.nlark.com/yuque/0/2024/png/43555360/1727591175837-6e2d0c53-753a-48b1-930f-c62eefcb3b21.png)

## 3. Configuring the PC IP Address

![](https://cdn.nlark.com/yuque/0/2024/png/43555360/1727591263299-7c31159c-50c6-4e4b-b8ad-d4a8453847c7.png)

## 4. Configuring the Board IP Address

```plain
root@OK8MP:~# ifconfig usb0 192.168.2.232
```

![](https://cdn.nlark.com/yuque/0/2024/png/43555360/1727591340116-0a29a38c-c160-4c5d-9376-523e0eac3289.png)

## 5. Test

![](https://cdn.nlark.com/yuque/0/2024/png/43555360/1727591394769-7cf36730-90be-493a-a7fa-208e01668f34.png)
