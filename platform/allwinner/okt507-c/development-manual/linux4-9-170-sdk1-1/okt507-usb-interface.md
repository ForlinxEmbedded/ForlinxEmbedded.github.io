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

## 1. Adding Kernel Configuration

Enter the kernel path and run the following command to open the graphical configuration interface:

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719884553188-c66b92ca-e24a-4e76-812d-c2c2a03f77fe.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719884553729-164b4e93-af66-4eb5-b6c5-85367307598c.png)

After configuration, select Save and exit.

## 2. Compiling the Source Code

Perform a full build directly; running `./build.sh config` will overwrite the changes just made.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719884554058-39c7a1e2-3f97-4b19-bb7d-794130bdbf0d.png)

To preserve these changes, refer to the Kernel Configuration application note and replace the generated `.config` file in the corresponding path.

## 3. Function Test

After the board boots, connect a phone over USB and run `ifconfig -a`; the `usb0` interface appears.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719884554360-3c868ed7-1018-485c-afb4-c36064199e2e.png)

Run `ifconfig usb0 up` to bring up the network interface.

Use `udhcpc` to obtain an IP address; when pinging an external network, add the `-I` option to specify the interface.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719884554579-bd5acc2d-fc47-438f-9395-3211d910b4a4.png)
