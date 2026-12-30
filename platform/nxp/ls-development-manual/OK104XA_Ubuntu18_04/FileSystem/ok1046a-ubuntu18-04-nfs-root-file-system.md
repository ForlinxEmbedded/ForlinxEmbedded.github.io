# OK1046A Ubuntu 18.04 NFS Mounting of the Root File System

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Forlinx **LS1046** platform running Ubuntu 18.04. Other platforms may also reference it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 11/05/2022 | V1.0 | Initial Version |

## 1. Overview

For embedded Linux development, mounting the root file system via NFS means the root file system does not need to be downloaded to FLASH (which also requires erasing before writing); it can be kept directly on the Linux host. Drivers developed under Linux likewise do not need to be downloaded to the development board's FLASH, making development very fast and convenient. The following records the procedure for mounting the root file system via NFS.

## 2. Modification Procedure

Modifications on the Ubuntu virtual machine:

## 2.1 Editing /etc/exports

```text

/home/nfs *(rw,sync,insecure,no_root_squash,no_all_squash,no_subtree_check)

```

`/home/nfs` is the NFS mount directory; other paths can also be customized

## 2.2 Restarting NFS

```text

/etc/init.d/nfs-kernel-server restart

```

## 2.3 Placing the File System in /home/nfs

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/FileSystem/ok1046a-ubuntu18-04-nfs-root-file-system/1721982134537_beef1833_bcd3_40c4_bc91_102b0074f229.png)

## 2.4 Modifying the ls1046ardb_boot.scr File

When you enter the `boot` command to start the kernel, the device additionally executes a boot script: `/boot/ls1046ardb_boot.scr`.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/FileSystem/ok1046a-ubuntu18-04-nfs-root-file-system/1721982156388_576933f1_11d4_4c70_8fca_6877127adeb0.png)

This script resides in the `/boot` directory of `/dev/mmcblk0p2` on the development board. During execution, it rewrites the `bootargs` environment variable, overwriting any `bootargs` previously set by the user, so the system cannot mount the root file system from the user-defined location.

`ls1046ardb_boot.scr` is a binary program, in which:

+ The source file is located at: `flexbuild/configs/board/ls1046ardb/manifest`
+ The compiled `.scr` file is located at: `flexbuild/build/firmware/u-boot/ls1046ardb/ls1046ardb_boot.scr`
+ The build command is: `flex-builder -i mkdistroscr -a arm64 -m ls1046ardb`

In the source manifest, the lines related to the boot setting `bootargs` are:

distroboot='part uuid $devtype $devnum:3 partuuid3; setenv bootargs console=ttyS0,115200 earlycon=uart8250,mmio,0x21c0500 root=PARTUUID=$partuuid3 rw rootwait board_name=$board_name serdes1=$serdes1 $othbootargs; if load $devtype $devnum:2 $load_addr /boot/uEnv.txt; then echo Importing environment from uEnv.txt ...; env import -t $load_addr $filesize; fi; load $devtype $devnum:2 $kernel_addr_r /boot/Image;load $devtype $devnum:2 $fdt_addr_r /boot/fsl-ls1046a-rdb-sdk-$serdes1-5a59.dtb; env exists secureboot && echo validating secureboot && run secureboot_validate;booti $kernel_addr_r - $fdt_addr_r'

Remove `setenv bootargs` from the statement above, rebuild the `.scr` program, and update it to the `boot` directory of partition 2 (`/dev/mmcblk0p2`) on the development board's eMMC. After that, commands set in U-Boot will no longer be overwritten.

## 2.5 Setting the bootargs Environment Variable in U-Boot

```text

=>setenv bootargs 'console=ttyS0,115200 earlycon=uart8250,mmio,0x21c0500 rootfstype=nfsroot root=/dev/nfs nfsroot=192.168.8.10:/home/nfs,proto=tcp,nfsvers=3,nolock ip=192.168.8.46:192.168.8.10:192.168.8.1:255.255.255.0::eth1:off board_name=$board_name serdes1=$serdes1 $othbootargs'
=>saveenv

```

`192.168.8.10` is the Ubuntu server IP and `192.168.8.46` is the development board IP; ensure both are on the same subnet and can ping each other. By default, the network interface used in U-Boot is `fm1-mac3`, named `eth1` at this stage; do not write `fm1-mac3` here.

After reboot, the root file system can be mounted via NFS

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/FileSystem/ok1046a-ubuntu18-04-nfs-root-file-system/1721982427544_e3dd377e_049e_474e_9458_87835b68ebc2.png)

Create a folder named `aaa` in `/home/nfs`

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/FileSystem/ok1046a-ubuntu18-04-nfs-root-file-system/1721982446049_429def8a_38ff_4762_85af_dcad7c45c11d.png)

You can see the `aaa` folder appear in the development board's root directory, confirming that NFS mounting succeeded

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/FileSystem/ok1046a-ubuntu18-04-nfs-root-file-system/1721982459108_83c2364a_9182_452d_b039_3923a8afd3aa.png)
