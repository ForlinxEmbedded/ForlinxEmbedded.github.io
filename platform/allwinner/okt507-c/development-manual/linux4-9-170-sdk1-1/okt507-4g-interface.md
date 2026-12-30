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

### 1. Modifying the Driver

#### 1) Adding the VID and PID of EC200A

```text
vi OKT507-linux-sdk/kernel/linux-4.9/drivers/usb/serial/option.c
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-4g-interface/1725419408883_dd182550_b201_45ed_b7f6_8d4113e1b055.png)

#### 2) Adding RNDIS Support

```text
vi OKT507-linux-sdk/kernel/linux-4.9/drivers/usb/serial/option.c
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-4g-interface/1725419409248_d1df0f1c_f3ed_42ec_9012_f1ad173f6cdc.png)

```text
vi OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/configs/sun50iw9p1smp_longan_defconfig
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-4g-interface/1725419409487_809d4788_d2fe_4de4_bce6_a48cd7512fbd.png)

### 2. Modifying the Dial-Up Program

Place Quectel's dial-up program `quectel-CM` in `OKT507-linux-sdk/platform/framework/auto/rootfs/usr/bin`.

Modify the dial-up script:

```text
vi OKT507-linux-sdk/platform/framework/auto/rootfs/usr/bin/ec20.sh
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-4g-interface/1725419409724_afb2c32f_637c_4622_b589_63fba39f784a.png)

Test following the EC20 test steps in section 4.20.2 of the User Manual.

## Attachments
