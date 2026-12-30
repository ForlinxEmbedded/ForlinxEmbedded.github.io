# OKT507 exFAT and NTFS File System Support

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
| 15/06/2023 | V1.0 | Initial Version |

## Overview

This document introduces the file system on the OKT507-C development board; users can refer to it for operation.

## I. OKT507 Support for exFAT and NTFS File Systems

### 1. Supporting exFAT

#### 1) Adding the exFAT Source Code

1. Extract `exfat.zip` to `OKT507-linux-sdk/kernel/linux-4.9/fs`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-exfat-ntfs-file-system/1725421756390_061583e5_ae4b_4280_9040_a0989ff6ca83.png)

2. Modify `fs/Makefile` by adding `obj-$(CONFIG_EXFAT_FS) += exfat/` under `obj-$(CONFIG_FAT_FS) += fat/`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-exfat-ntfs-file-system/1725421756716_32d353f8_a717_4283_85d7_866000903950.png)

3. Modify `fs/Kconfig` by adding `source "fs/exfat/Kconfig"` under `source "fs/fat/Kconfig"`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-exfat-ntfs-file-system/1725421756962_dcd75a7f_726a_47b1_ac3c_c1c161590609.png)

4. Enter the graphical configuration interface to configure the exFAT option.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-exfat-ntfs-file-system/1725421757193_4dfa75ff_e858_4ad6_9d48_1b919cacc940.png)

After modification, rebuild the source code, package the image, and flash it to the board; exFAT USB drives will be mounted automatically.

### 2. Supporting NTFS

#### 1) Compiling the NTFS Source Code

1. Extract `ntfs-3g_ntfsprogs-2021.8.22.tgz` to the development environment.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-exfat-ntfs-file-system/1725421757477_406710e7_7aeb_4229_800c_0ab885f7bbd4.png)

2. Generate the Makefile.

```text
./configure CC=aarch64-linux-gnu-gcc -host=arm-linux --prefix=/home/forlinx/work/ntfs-3g_ntfsprogs-2021.8.22/usr --exec-prefix=/home/forlinx/work/ntfs-3g_ntfsprogs-2021.8.22/usr
```

3. Compile and install.

```text
make
make install
```

4. Copy the generated files.

The `bin` and `lib` folders are generated under `/home/ntfs-3g_ntfsprogs-2021.8.22/usr/`; copy `bin/ntfs-3g` and the `/lib` folder to the board.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-exfat-ntfs-file-system/1725421757730_7792a77d_77c0_4f76_8391_512fb815b3f1.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-exfat-ntfs-file-system/1725421757972_f0e32e54_1876_4b9f_8401_f67715b9faa2.png)

Extract `lib.tar.bz2` to `/lib` on the board:

```text
tar xvf lib.tar.bz2 –C /lib
```

Copy `ntfs-3g` to `/bin` on the board and grant execute permissions.

```text
chmod 777 /bin/ntfs-3g
```

Replace the auto-mount script `/etc/udev/scripts/mount.sh` and grant permissions.

```text
chmod 777 /etc/udev/scripts/mount.sh
```

After modification, NTFS USB drives can be mounted automatically.

## Attachments
