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

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/interface-usage/okmx8mp-linux5-4-70-type-c-rndis-virtual-ethernet/1727573113132_35908475_9873_4b19_bfe2_ce2cbd5944f4.png)

At this point, a new USB serial device appears in Windows Device Manager, indicating that the RNDIS driver is not yet installed on the PC.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/interface-usage/okmx8mp-linux5-4-70-type-c-rndis-virtual-ethernet/1727573183287_892749bd_9537_4b05_8d3e_577fc7195a63.png)

## 2. Installing the RNDIS Driver on the PC

Windows driver: [Download](https://dl.sipeed.com/fileList/MaixSense/Drivers/Ethernet_RNDIS_drivers_20220808.zip)

To install the driver:

Select the corresponding device in Device Manager, right-click **Properties** -> **Driver** -> **Update Driver**.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/interface-usage/okmx8mp-linux5-4-70-type-c-rndis-virtual-ethernet/1727590612028_1c11b508_8646_419b_9e2f_e879cc2038e8.png)

Select the extracted driver files. After installation, the result is as follows:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/interface-usage/okmx8mp-linux5-4-70-type-c-rndis-virtual-ethernet/1727590980306_8674f6d1_15d0_42a8_b170_887907ad0b49.png)

A new network device appears under Network Adapters in Device Manager.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/interface-usage/okmx8mp-linux5-4-70-type-c-rndis-virtual-ethernet/1727591025776_bb97dd7a_b962_4aa0_bcb7_132822778822.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/interface-usage/okmx8mp-linux5-4-70-type-c-rndis-virtual-ethernet/1727591175837_6e2d0c53_753a_48b1_930f_c62eefcb3b21.png)

## 3. Configuring the PC IP Address

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/interface-usage/okmx8mp-linux5-4-70-type-c-rndis-virtual-ethernet/1727591263299_7c31159c_50c6_4e4b_b8ad_d4a8453847c7.png)

## 4. Configuring the Board IP Address

```plain
root@OK8MP:~# ifconfig usb0 192.168.2.232
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/interface-usage/okmx8mp-linux5-4-70-type-c-rndis-virtual-ethernet/1727591340116_0a29a38c_c160_4c5d_9376_523e0eac3289.png)

## 5. Test

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/interface-usage/okmx8mp-linux5-4-70-type-c-rndis-virtual-ethernet/1727591394769_7cf36730_90be_493a_a7fa_208e01668f34.png)
