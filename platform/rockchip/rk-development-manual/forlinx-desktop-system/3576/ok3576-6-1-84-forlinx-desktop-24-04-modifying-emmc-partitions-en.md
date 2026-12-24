# OK3576 6.1.84 Forlinx Desktop 24.04 Modifying eMMC Partitions

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/12/2025 | V1.0 | Initial release |


## Overview

This manual describes how to modify the eMMC partition layout.

On RK platforms, eMMC partitions are defined in `parameter.txt`, which takes effect when building `update.img`.

The `parameter.txt` path is `device/rockchip/.chips/ok3576/parameter.txt`.

## 1. Emergency Mode

If the `oem` or `userdata` partition is deleted, the system enters emergency mode on boot and requires a check. Enter `root` at the prompt to access emergency mode.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3576/ok3576-6-1-84-forlinx-desktop-24-04-modifying-emmc-partitions-en/1761550341495_d7c71318_2aff_443a_b733_fdbf0e79df2e.png)

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3576/ok3576-6-1-84-forlinx-desktop-24-04-modifying-emmc-partitions-en/1761631838593_3b5a18a9_82d0_4104_944c_5eaf664fc2cd.png)

Emergency mode is a special state provided by the Linux kernel so that a system administrator can still perform limited operations after a serious error. In this mode the root file system is usually mounted read-only and non-essential services are not started, minimizing potential damage.

## 2. Modification Methods

### Method 1: Change the eMMC Partition Layout

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3576/ok3576-6-1-84-forlinx-desktop-24-04-modifying-emmc-partitions-en/1761632945447_1f5c353b_e065_4288_9f7c_c594b1ee8246.png)

From the source code, the `userdata` image size is 199 MB. Allocating too little space to `userdata` may cause the kernel to fail to boot. The following example allocates 1 GB to `userdata`:

```text
CMDLINE: mtdparts=:0x00002000@0x00004000(uboot),0x00002000@0x00006000(misc),0x00020000@0x00008000(boot),0x00080000@0x00028000(recovery),0x00010000@0x000A8000(logo),0x00160000@0x000B8000(userdata),0x00040000@0x00258000(oem),-@0x00298000(rootfs:grow)
```text
The memory allocation after a full build and flash is shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3576/ok3576-6-1-84-forlinx-desktop-24-04-modifying-emmc-partitions-en/1761636995098_1782ebb7_a00e_4467_b9c0_dff622aa0812.png)

### Method 2: Modify File System Mount Checks

At boot, the system reads `/etc/fstab` to mount partitions automatically. If its entries do not match the new partition table, the system enters emergency mode because a partition to be mount cannot be found.

Edit the partition table to remove the `oem` and `userdata` partitions and make `rootfs` the last partition:

```text
CMDLINE: mtdparts=:0x00002000@0x00004000(uboot),0x00002000@0x00006000(misc),0x00020000@0x00008000(boot),0x00080000@0x00028000(recovery),0x00010000@0x000A8000(logo),-@0x000B8000(rootfs:grow)
```text
Mount the file system, comment out the last two lines in `fstab` that check the `oem` and `userdata` partitions, and then unmount it:

```text
forlinx@OK3576:~/work/ubuntu-git/OK3576-linux6.1.84-source/ubuntu$ mkdir rootfs
forlinx@OK3576:~/work/ubuntu-git/OK3576-linux6.1.84-source/ubuntu$ sudo mount noble-rootfs.img rootfs
forlinx@OK3576:~/work/ubuntu-git/OK3576-linux6.1.84-source/ubuntu$ cd rootfs/
forlinx@OK3576:~/work/ubuntu-git/OK3576-linux6.1.84-source/ubuntu/rootfs$ sudo vi etc/fstab
```text
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3576/ok3576-6-1-84-forlinx-desktop-24-04-modifying-emmc-partitions-en/1761638842697_689e2ff2_0630_441c_bbe5_7299473c3f6b.png)

```text
forlinx@OK3576:~/work/ubuntu-git/OK3576-linux6.1.84-source/ubuntu$ sudo umount rootfs
```text
Result after modification:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3576/ok3576-6-1-84-forlinx-desktop-24-04-modifying-emmc-partitions-en/1761640043339_beb3a565_25f0_46bb_beb9_1087ca4d8194.png)
