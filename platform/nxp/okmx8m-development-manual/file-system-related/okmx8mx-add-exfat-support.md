# OKMX8MX Adding exFAT File System Support

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

> **Note:** The OKMX8MP kernel source includes the exFAT driver by default. The OKMX8MM kernel source does not; download it separately.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 14/01/2025 | V1.0 | Initial Version |

## Overview

This document describes how to add exFAT support on the OKMX8MP Linux 5.4.70 system. By default only FAT32 is supported.

## OKMX8MP

The default kernel includes the exFAT driver; simply enable the configuration option in `OK8MP-C_defconfig` and rebuild.

`arch/arm64/configs/OK8MP-C_defconfig`

![](https://cdn.nlark.com/yuque/0/2024/png/43555360/1727681675581-6764c2dd-60db-43cf-b322-9dfd4cc17f8b.png)

The exFAT driver is located by default under `drivers/staging/exfat/`.

## OKMX8MM

The default kernel source does not include the exFAT driver. Download the driver source first, place it in the kernel tree, and build it to support exFAT.

## 1. Downloading the Source

Clone the driver source with `git clone`:

```plain
git clone https://github.com/arter97/exfat-linux
```

Copy the cloned directory into `OK8MM-linux-kernel/fs/` and rename it to `exfat`.

```plain
cp -r exfat-linux OK8MM-linux-sdk/OK8MM-linux-kernel/fs/exfat
```

## 2. Adding Build Rules

Modify `Kconfig` and `Makefile` under `OK8MM-linux-kernel/fs/`.

In `Kconfig`, add the following under `source "fs/fat/Kconfig"`:

```plain
source "fs/exfat/Kconfig"
```

![](https://cdn.nlark.com/yuque/0/2024/png/43555360/1727659312439-fae27a36-7771-4060-9ae9-dda5448d288a.png)

Add the following to `Makefile`:

```plain
obj-$(CONFIG_EXFAT_FS)  += exfat/
```

![](https://cdn.nlark.com/yuque/0/2024/png/43555360/1727661493762-7a5677eb-fe63-47c3-9fb2-d3a8c21ed04b.png)

Modify `defconfig` to add `CONFIG_EXFAT_FS`:

```plain
 vim arch/arm64/configs/defconfig
 CONFIG_EXFAT_FS=y
```

![](https://cdn.nlark.com/yuque/0/2024/png/43555360/1727680108239-fa21add6-a3fa-4821-ab9c-5ce3c7d08d81.png)

Build the kernel:

```plain
make linux
```

## 3. Verification

After flashing the kernel, insert a USB drive formatted as exFAT into the development board and check with `fdisk -l` that it is recognized.

```plain
fdisk -l
```

![](https://cdn.nlark.com/yuque/0/2024/png/43555360/1727681481518-419b459b-4233-443a-ac9a-7baaf1dc16b8.png)
