# OKA40i File System Application Note

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKA40i-C platforms running Linux 3.10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 30/09/2022 | V1.0 | Initial Version |
| 07/11/2023 | V1.1 | Added the method for supporting NTFS and exFAT USB flash drives. |

## Overview

This document introduces the file system on the OKA40i-C development board; users can refer to it for operation.

## I. Using Buildroot

## 1.1 Related Paths

Buildroot source path:

A40i/lichee/buildroot-201611

Path of the `.config` actually used:

A40i/lichee/out/sun8iw11p1/linux/common/buildroot

Software packages to be built for the target

A40i/lichee/out/sun8iw11p1/linux/common/buildroot/build

Target output path:

A40i/lichee/out/sun8iw11p1/linux/common/buildroot/target

## 1.2 Building an Individual Buildroot Package

1. Configure the configuration file accordingly and compile normally. The final output path for newly added configurations is

A40i/lichee/out/sun8iw11p1/linux/common/buildroot/target

1. Rename `target` to `targetbak` and create a new empty `target` directory.

2. Enter the Buildroot source path and run `sudo make <package>-rebuild O=<path of .config>`.

Example:

Building `i2c-tools` individually

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728721751706-ea342760-e839-468c-b4fe-71dd851bdde0.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728721751973-938bcf54-8705-4caf-bc15-02ea33eafb2f.png)

1. After compilation, the generated files appear in the target path, i.e. the newly created empty `target` directory.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728721752174-ff7055d9-293a-49bb-81d0-0d650320a2ee.png)

## II. Adapting NTFS and exFAT USB Drives

The kernel needs exFAT source support: extract `exfat.zip` from the attachment to `linux-3.10/fs/`.

Modify `linux-3.10/fs/Kconfig` by adding `source "fs/exfat/Kconfig"` under `source "fs/fat/Kconfig"`.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728721752407-908c30c7-1d26-4d83-8c2f-f77b0aa44516.png)

Modify `linux-3.10/fs/Makefile` by adding `obj-$(CONFIG_EXFAT_FS) += exfat/`.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728721752618-c2dba94c-cd6d-4125-9a77-00c96832f63c.png)

In menuconfig, select the option at the following path:

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728721752889-370883b9-17ab-4940-b8f0-9690a60d6622.png)

Place `mount.sh` from the attachment into `buildroot-201611/target/user_rootfs_extra/etc/udev/` and modify `buildroot-201611/target/user_rootfs_extra/etc/udev/rules.d/90_storage.rules`.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728721753124-a34a63d7-4adb-4daa-9dce-7a3e4ebece52.png)

After modification, compile and package, flash the image, and insert an NTFS or exFAT USB drive; it mounts normally.

## Attachments
