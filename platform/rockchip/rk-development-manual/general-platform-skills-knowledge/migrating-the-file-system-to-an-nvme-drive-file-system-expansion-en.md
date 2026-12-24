# Migrating the File System to an NVMe Drive (File System Expansion)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 07/02/2025 | V1.0 | Initial release |


## Overview

This document describes how to migrate the file system on an RK platform to an NVMe drive (file system expansion), using the OK3588 development board as an example.

## 1. Hardware Preparation

Connect an NVMe drive to the PCIe 2.0 interface on the OK3588 development board using an adapter board.

![OK3588 PCIe to NVMe adapter](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/general-platform-skills-knowledge/migrating-the-file-system-to-an-nvme-drive-file-system-expansion-en/1731134871260_7b9acff6_7296_4eed_a3bc_0430c02eb979.png)

## 2. Format the Drive and Copy the File System Image

Run `blkid` to check the partition device node and confirm the filesystem type is ext4:

```text
root@ok3588:/# blkid
/dev/nvme0n1p1: LABEL="nvme0n1p1" UUID="1faf1dfc-8437-4d7d-a221-a7a031e067f1" TYPE="ext4"
/dev/nvme0n1: UUID="0ebe2edd-d460-4fa5-bde4-caef3b7ab381" TYPE="ext4"
```text
If the drive partition is not ext4, format it directly on the board:

```text
mkfs.ext4 /dev/nvme0n1p1
```text
Locate the file system image in the source tree. Linux and Ubuntu file system images are stored at:

- `OK3588-linux-fs/linuxfs/`
- `OK3588-linux-fs/ubuntu/`

Transfer the file system to the development board. There are several methods: copy it to a USB drive or TF card and mount the media on the board, or transfer it directly to eMMC over SSH or ADB. The goal is to create a drive containing the file system; if you can connect and mount the drive directly on a PC, you may also format it and run `dd` in the VM development environment, then attach the drive to the board for boot and mounting.

The following example uses the Ubuntu 20 file system image from the source tree. Once the image is accessible on the board, go to its directory and write it to the drive with `dd`:

```text
dd if=focal-rootfs.img of=/dev/nvme0n1p1 bs=4M status=progress conv=fsync
```text
## 3. Change the Root File System Mount Path

Modify `bootargs` to use the NVMe device node as the root file system:

File: `OK3588_Linux_fs/kernel/arch/arm64/boot/dts/rockchip/OK3588-C-Linux.dts`

```text
bootargs = "earlycon=uart8250,mmio32,0xfeb50000 console=ttyFIQ0 irqchip.gicv3_pseudo_nmi=0 root=/dev/nvme0n1p1 rw rootwait";
```text
Build the kernel image separately as described in the user compilation manual and flash `boot.img` alone with Rockchip Development Tool. After a normal boot, resize the file system partition:

```text
resize2fs /dev/nvme0n1p1
```text
```text
root@ok3588:~# df -Th
Filesystem     Type      Size  Used Avail Use% Mounted on
/dev/root      ext4      230G  2.9G  218G   2% /
devtmpfs       devtmpfs  3.8G     0  3.8G   0% /dev
tmpfs          tmpfs     3.9G     0  3.9G   0% /dev/shm
tmpfs          tmpfs     787M  2.1M  784M   1% /run
tmpfs          tmpfs     5.0M  4.0K  5.0M   1% /run/lock
tmpfs          tmpfs     3.9G     0  3.9G   0% /sys/fs/cgroup
tmpfs          tmpfs     3.9G     64K  3.9G   1% /tmp
/dev/mmcblk0p7 ext2      128M   12M  110M  10% /oem
/dev/mmcblk0p8 ext2       43G  289M   41G   1% /userdata
/dev/mmcblk1p1 vfat       15G  9.1G  5.8G  62% /run/media/mmcblk1p1
tmpfs          tmpfs     787M   36K  786M   1% /run/user/1000
tmpfs          tmpfs     787M     0  787M   0% /run/user/0
```text
