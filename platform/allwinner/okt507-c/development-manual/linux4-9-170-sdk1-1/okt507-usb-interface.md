# OKT507 USB Interface

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKT507-C platforms running Linux 4.9.170. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 08/10/2023 | V1.0 | Initial Version |

## Overview

This document introduces the USB interface on the OKT507-C development board; users can refer to it for operation.

## I. Sharing a Phone's Network over USB on OKT507 Linux

### 1. Adding Kernel Configuration

Enter the kernel path and run the following command to open the graphical configuration interface:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-usb-interface/1719884553188_c66b92ca_e24a_4e76_812d_c2c2a03f77fe.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-usb-interface/1719884553729_164b4e93_af66_4eb5_b6c5_85367307598c.png)

After configuration, select Save and exit.

### 2. Compiling the Source Code

Perform a full build directly; running `./build.sh config` will overwrite the changes just made.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-usb-interface/1719884554058_39c7a1e2_3f97_4b19_bb7d_794130bdbf0d.png)

To preserve these changes, refer to the Kernel Configuration application note and replace the generated `.config` file in the corresponding path.

### 3. Function Test

After the board boots, connect a phone over USB and run `ifconfig -a`; the `usb0` interface appears.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-usb-interface/1719884554360_3c868ed7_1018_485c_afb4_c36064199e2e.png)

Run `ifconfig usb0 up` to bring up the network interface.

Use `udhcpc` to obtain an IP address; when pinging an external network, add the `-I` option to specify the interface.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-usb-interface/1719884554579_bd5acc2d_fc47_438f_9395_3211d910b4a4.png)
