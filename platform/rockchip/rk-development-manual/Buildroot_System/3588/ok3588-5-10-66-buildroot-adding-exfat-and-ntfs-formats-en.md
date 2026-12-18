# OK3588 5.10.66 Buildroot Adding the exFAT and NTFS Filesystem Formats

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 22/09/2025 | V1.0 | Initial release |

## Overview

OK3588 5.10.66 Buildroot: adding the exFAT and NTFS filesystem formats.

Background: On the OK3588 development board with Linux 5.10, a mounted TF memory card has only read permission in NTFS format, and cannot be mounted normally in exFAT format.

### Formatting the Storage Device to Different Filesystem Formats with Windows Built-in Tools

Shortcut: Win + X

Select **Disk Management**.

![Disk Management](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-66-buildroot-adding-exfat-and-ntfs-formats-en/1734915012934_b6075ebb_0d52_46f7_a165_624d511c1b58.png)

Select the partition corresponding to the storage device, **right-click** and select **Format**, choose the required filesystem format, and click OK.

![Format partition dialog](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-66-buildroot-adding-exfat-and-ntfs-formats-en/1734915039708_c24c2778_ca49_4594_a824_4db18ad7c76d.png)

### Adding exFAT and NTFS Formats to the Buildroot System

1. Add the following configuration in the Buildroot configuration items.

![Buildroot configuration](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-66-buildroot-adding-exfat-and-ntfs-formats-en/1734915066181_780ab298_0079_4789_ba30_5a9719cbc7ed.png)

2. Select to flash `rootfs.ext2` to the development board separately.

### Test

#### Testing the exFAT Format

1. Check the exFAT-format TF card with the `exfatfsck` tool.

```shell
root@ok3588:/# exfatfsck /dev/mmcblk1p1
exfatfsck 1.3.0
Checking file system on /dev/mmcblk1p1.
WARN: volume was not unmounted cleanly.
File system version           1.0
Sector size                 512 bytes
Cluster size                 32 KB
Volume size                  15 GB
Used space                 3296 KB
Available space              15 GB
Totally 1 directories and 2 files.
File system checking finished. No errors found.

```

exFAT cannot be mounted automatically; you need to check the node where the TF card is located.

```shell
root@ok3588:/# fdisk -l
Found valid GPT with protective MBR; using GPT

Disk /dev/mmcblk0: 244285440 sectors,  496M
Logical sector size: 512
Disk identifier (GUID): ef6f0000-0000-4e12-8000-415a00002330
Partition table holds up to 128 entries
First usable sector is 34, last usable sector is 244285406

Number  Start (sector)    End (sector)  Size Name
     1           16384           24575 4096K uboot
     2           24576           32767 4096K misc
     3           32768          163839 64.0M boot
     4          163840          425983  128M recovery
     5          425984          491519 32.0M backup
     6          491520        29851647 14.0G rootfs
     7        29851648        30113791  128M oem
     8        30113792       244285406  102G userdata
Disk /dev/mmcblk1: 15 GB, 15931539456 bytes, 31116288 sectors
1936 cylinders, 255 heads, 63 sectors/track
Units: sectors of 1 * 512 = 512 bytes

Device       Boot StartCHS    EndCHS        StartLBA     EndLBA    Sectors  Size Id Type
/dev/mmcblk1p1    0,130,3     1023,254,63       8192   31116287   31108096 14.8G  7 HPFS/NTFS

```

Mount

```shell
root@ok3588:/run/media# mkdir ss
root@ok3588:/run/media# mount -t exfat /dev/mmcblk1p1 /run/media/ss/
FUSE exfat 1.3.0
WARN: volume was not unmounted cleanly.

```

After that, you can read and write normally.

#### Testing the NTFS Format

The NTFS format can be mounted automatically, but is read-only.

```shell
root@ok3588:/userdata# df -h
Filesystem      Size  Used Avail Use% Mounted on
/dev/root        14G  1.2G   13G   9% /
devtmpfs        7.7G  8.0K  7.7G   1% /dev
tmpfs           7.8G  624K  7.8G   1% /tmp
tmpfs           7.8G  580K  7.8G   1% /run
tmpfs           7.8G     0  7.8G   0% /dev/shm
/dev/mmcblk0p8  291M  289M     0 100% /run/media/mmcblk0p8
/dev/mmcblk0p7  128M   12M  110M  10% /run/media/mmcblk0p7
/dev/mmcblk1p1   15G   41M   15G   1% /run/media/mmcblk1p1
root@ok3588:/userdata# fdisk -l
Found valid GPT with protective MBR; using GPT

Disk /dev/mmcblk0: 244285440 sectors,  496M
Logical sector size: 512
Disk identifier (GUID): ef6f0000-0000-4e12-8000-415a00002330
Partition table holds up to 128 entries
First usable sector is 34, last usable sector is 244285406

Number  Start (sector)    End (sector)  Size Name
     1           16384           24575 4096K uboot
     2           24576           32767 4096K misc
     3           32768          163839 64.0M boot
     4          163840          425983  128M recovery
     5          425984          491519 32.0M backup
     6          491520        29851647 14.0G rootfs
     7        29851648        30113791  128M oem
     8        30113792       244285406  102G userdata
Disk /dev/mmcblk1: 15 GB, 15931539456 bytes, 31116288 sectors
1936 cylinders, 255 heads, 63 sectors/track
Units: sectors of 1 * 512 = 512 bytes

Device       Boot StartCHS    EndCHS        StartLBA     EndLBA    Sectors  Size Id Type
/dev/mmcblk1p1    0,130,3     1023,254,63       8192   31116287   31108096 14.8G  7 HPFS/NTFS

```

![Mounted filesystem information](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-66-buildroot-adding-exfat-and-ntfs-formats-en/1734915118877_efd41be2_06d7_44b1_98a1_d8a315765e53.png)

Mount:/n/n1. Since it is already mounted under `/run/media/`, unmount it first.

```shell
umount /dev/mmcblk1p1
```

2. Mount the NTFS filesystem as read-write with the following command.

```shell
mount -t ntfs-3g /dev/mmcblk1p1 /run/media/ntfs_fs/
```

3. Now you can read and write normally.

```shell
root@ok3588:/run/media# vi aa.txt
root@ok3588:/run/media# sync
root@ok3588:/run/media# cat aa.txt
test_ntfs
```
