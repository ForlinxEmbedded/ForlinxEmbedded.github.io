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

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1721961346410-adab6954-62f6-4cd0-acf6-fdbe9a0e4d27.png)

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1721961397836-2cde97bd-d989-4c5c-8f93-2ed896ac7630.png)

## **1.2 Modifying Boot Parameters**

Change the boot parameters to the following.

Source path: `flexbuild/configs/board/ls1046ardb/manifest`

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1721961489172-463c2c29-ebe4-48d7-9128-7dffd29cb9e9.png)

## **1.3 Building**

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1721961524447-649c6375-e1e0-4d76-a65c-bdd6b7243c2a.png)

## **1.4 Flashing**

As shown, UART2 is now connected and the debug serial port works normally.

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1721961552638-fbbab277-2f1d-4bb2-86c3-8db2a463f25d.png)

![](https://cdn.nlark.com/yuque/0/2024/png/43856062/1721961570723-08a79493-b40e-4063-846a-e2ac2bc4e5d4.png)
