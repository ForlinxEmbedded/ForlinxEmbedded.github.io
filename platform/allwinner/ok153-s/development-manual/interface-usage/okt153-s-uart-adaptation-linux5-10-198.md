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

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-uart-adaptation-linux5-10-198/1785485177939_7fd8ce50_0dcd_439d_b971_85877556a7a6.png)

To multiplex UART5 to other pins, refer to the pin multiplexing table. For example, to multiplex it to PE5 and PE6, comment out and disable all functions using PE5 and PE6 in the device tree, then change the `uart5` pins to PE5 and PE6.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-uart-adaptation-linux5-10-198/1785485910299_585ada4e_5938_41ad_8db8_64c67f386370.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-uart-adaptation-linux5-10-198/1785486070150_39a64ac1_1b32_4e6f_b7eb_48ea35ce5c2d.png)

## **2. Calling the Interface**

When writing an application that uses `uart5`, you can call the node shown in the figure directly. To enable another UART, change `disabled` to `okay` under the desired node; the corresponding `ttyAS4` node will then be created under `/dev` on the board.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-uart-adaptation-linux5-10-198/1785486593276_65fe9cef_a45c_40a2_beba_c25cf40fd242.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-uart-adaptation-linux5-10-198/1785487349395_16ba3027_933f_4ba1_91ff_b3034b5124b2.png)

## 3. Test Method

After a full build and flashing to the board, the `ttyAS4` node appears, which corresponds to UART4.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-uart-adaptation-linux5-10-198/1785487389207_846edf4d_67ac_4e7a_a4af_560912a47f02.png)
