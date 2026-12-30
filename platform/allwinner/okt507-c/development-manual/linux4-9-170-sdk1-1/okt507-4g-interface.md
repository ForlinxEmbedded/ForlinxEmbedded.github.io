# OKT507 4G Module Interface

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
| 20/06/2023 | V1.0 | Initial Version |

## Overview

This document introduces the 4G interface on the OKT507-C development board; users can refer to it for operation.

## I. Adapting the EC200A Module on OKT507

## 1. Modifying the Driver

### 1) Adding the VID and PID of EC200A

```text
vi OKT507-linux-sdk/kernel/linux-4.9/drivers/usb/serial/option.c
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1725419408883-dd182550-b201-45ed-b7f6-8d4113e1b055.png)

### 2) Adding RNDIS Support

```text
vi OKT507-linux-sdk/kernel/linux-4.9/drivers/usb/serial/option.c
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1725419409248-d1df0f1c-f3ed-42ec-9012-f1ad173f6cdc.png)

```text
vi OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/configs/sun50iw9p1smp_longan_defconfig
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1725419409487-809d4788-d2fe-4de4-bce6-a48cd7512fbd.png)

## 2. Modifying the Dial-Up Program

Place Quectel's dial-up program `quectel-CM` in `OKT507-linux-sdk/platform/framework/auto/rootfs/usr/bin`.

Modify the dial-up script:

```text
vi OKT507-linux-sdk/platform/framework/auto/rootfs/usr/bin/ec20.sh
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1725419409724-afb2c32f-637c-4622-b589-63fba39f784a.png)

Test following the EC20 test steps in section 4.20.2 of the User Manual.

## Attachments
