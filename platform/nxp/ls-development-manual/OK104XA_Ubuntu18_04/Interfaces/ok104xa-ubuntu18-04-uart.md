# OK104xA Ubuntu 18.04 UART

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Forlinx OK104xA-C3 platform. Other platforms may also reference it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 01/10/2022 | V1.0 | Initial Version |

## 1. Changing the Debug Serial Port

The OK104xA-C3 base board has four UART ports, with UART1 as the debug serial port. Their default device names on the development board are `ttyS0`, `ttyS1`, `ttyS2`, and `ttyS3`.

This section uses the OK1046A-C3 development board as an example to change the debug serial port to UART2.

## 1.1 Modifying U-Boot

Change the `console` environment variable to the following.

Source path: `flexbuild/packages/firmware/u-boot/include/configs/ls1046a_common.h`

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/Interfaces/ok104xa-ubuntu18-04-uart/1721961346410_adab6954_62f6_4cd0_acf6_fdbe9a0e4d27.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/Interfaces/ok104xa-ubuntu18-04-uart/1721961397836_2cde97bd_d989_4c5c_8f93_2ed896ac7630.png)

## **1.2 Modifying Boot Parameters**

Change the boot parameters to the following.

Source path: `flexbuild/configs/board/ls1046ardb/manifest`

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/Interfaces/ok104xa-ubuntu18-04-uart/1721961489172_463c2c29_ebe4_48d7_9128_7dffd29cb9e9.png)

## **1.3 Building**

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/Interfaces/ok104xa-ubuntu18-04-uart/1721961524447_649c6375_e1e0_4d76_a65c_bdd6b7243c2a.png)

## **1.4 Flashing**

As shown, UART2 is now connected and the debug serial port works normally.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/Interfaces/ok104xa-ubuntu18-04-uart/1721961552638_fbbab277_2f1d_4bb2_86c3_8db2a463f25d.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/Interfaces/ok104xa-ubuntu18-04-uart/1721961570723_08a79493_b40e_4063_846a_e2ac2bc4e5d4.png)
