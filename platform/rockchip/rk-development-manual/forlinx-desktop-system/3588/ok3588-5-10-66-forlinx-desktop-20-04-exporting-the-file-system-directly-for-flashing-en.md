# OK3588 5.10.66 Forlinx Desktop 20.04 Exporting the File System Directly for Flashing

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 17/06/2025 | V1.0 | Initial release |


## Overview

This document describes how to export the Forlinx Desktop file system for image duplication and flashing.

**Note: Keep the source development board's file system unchanged during testing. Flash the exported file system to another board, and perform the full changeover only after verification succeeds.**

## Use Cases

1. The customer installed a custom environment in the Forlinx Desktop image and, due to resource or environment limitations, does not want to export the file system by connecting to a virtual machine and using incremental `rsync` synchronization.
2. In a field environment, the file system needs to be preserved to reproduce an issue. Operating directly through the serial console is convenient, and once commands are verified they can be organized into a script for repeated execution.

## Test Setup

OK3588 development board, a USB drive or TF card with sufficient capacity, a USB Type-C cable, the RK OTG flashing/debug environment, and the related materials from this manual.

The attached archive contains a statically compiled `ntfs-3g` tool and its source code:

[Related Materials.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2025/rar/45471242/1750218127546-97031772-95bf-4707-83a8-f763130a0227.rar)

This method was also verified on the OK3568 platform; OK3568 tool: [ntfs-3g-2017.3.23.tar](https://forlinx-book.yuque.com/attachments/yuque/0/2025/tar/46863139/1750385573570-e292cf34-59d5-4759-a4e0-75b378db24fb.tar). Extract it to the root directory of the development board.

## 1. Preparation

Check that the USB drive or TF card used to store the exported Forlinx Desktop file system is formatted as NTFS; if not, format it as NTFS.

### 1.1 Checking the USB Drive Partition Format

After plugging the USB drive into the development board running Forlinx Desktop, run `lsblk -f` and check the `FSTYPE` column:

```text
root@ok3588:~# lsblk -f
NAME         FSTYPE LABEL UUID                                 FSAVAIL FSUSE% MOUNTPOINT
sda
└─sda1       ntfs         7A32AD6D32AD2ED7                       58.5G     0% /run/media/sda1
mmcblk0
├─mmcblk0p1
├─mmcblk0p2
├─mmcblk0p3
├─mmcblk0p4
├─mmcblk0p5
├─mmcblk0p6                                                     306.7M    86% /
├─mmcblk0p7                                                     109.4M     9% /oem
└─mmcblk0p8                                                      96.2G     0% /userdata
mmcblk0boot0
mmcblk0boot1
```text
### 1.2 Formatting the USB Drive as NTFS

There are several ways to format; two examples:

1. Format in Windows: select the partition, choose NTFS in Quick Format, and wait for completion.
2. Format on the development board: plug in the USB drive, run `lsblk` to check `MOUNTPOINT`, unmount it if mounted, then use `mkfs.ntfs`:

```text
umount /run/media/sda1
```text
```text
mkfs.ntfs -F -Q /dev/sda1
```text
### 1.3 Copying ntfs-3g to the USB Drive

Download and extract the attached archive; the `ntfs-3g` file is the statically compiled tool. Copy it to the NTFS USB drive and plug the drive into the development board.

## 2. Exporting the System Image

### 2.1 Entering Recovery Mode

- Confirm Recovery mode: the SoM's blue heartbeat LED should be steady on and the host name should be `RK3588`:

```text
root@RK3588:/#
```text
- Ways to enter Recovery mode:
  1. After the system starts, or from the U-Boot command line, run the following over the debug serial port and wait for reboot into Recovery mode:

```text
reboot recovery
```text
  2. Keep the board's `typec0` port disconnected from the Windows PC, hold the board's Recovery button while powering on, and wait for Recovery mode to start.

### 2.2 Remounting the USB Drive with ntfs-3g

Check with `mount`: the NTFS USB drive is mounted read-only by default in Recovery mode:

```text
root@RK3588:/# mount
none on / type rootfs (rw)
devtmpfs on /dev type devtmpfs (rw,relatime,size=7982760k,nr_inodes=1995690,mode=755)
proc on /proc type proc (rw,relatime)
devpts on /dev/pts type devpts (rw,relatime,gid=5,mode=620,ptmxmode=000)
tmpfs on /dev/shm type tmpfs (rw,relatime,size=8135776k,nr_inodes=2033944,mode=777)
tmpfs on /tmp type tmpfs (rw,relatime,size=8135776k,nr_inodes=2033944)
tmpfs on /run type tmpfs (rw,nosuid,nodev,relatime,size=8135776k,nr_inodes=2033944,mode=755)
sysfs on /sys type sysfs (rw,relatime)
debugfs on /sys/kernel/debug type debugfs (rw,relatime)
pstore on /sys/fs/pstore type pstore (rw,relatime)
none on /sys/kernel/config type configfs (rw,relatime)
adb on /dev/usb-ffs/adb type functionfs (rw,relatime)
/dev/block/by-name/userdata on /userdata type ext2 (rw,nodev,noatime,nodiratime)
/dev/sda1 on /media/udisk0 type ntfs (ro,nodev,noexec,noatime,nodiratime,uid=0,gid=0,fmask=0177,dmask=077,nls=utf8,errors=continue,mft_zone_multiplier=1)
```text
Because it is read-only, copy `ntfs-3g` from the USB drive to `/bin` and grant execute permission:

```text
cp /media/udisk0/ntfs-3g /bin/
chmod +x /bin/ntfs-3g
```text
Unmount the USB drive and remount it read-write with `ntfs-3g`:

```text
umount /media/udisk0
/bin/ntfs-3g /dev/sda1 /media/udisk0
```text
Check with `mount` again; the partition is now mounted read-write:

```text
root@RK3588:/# mount
none on / type rootfs (rw)
devtmpfs on /dev type devtmpfs (rw,relatime,size=7982760k,nr_inodes=1995690,mode=755)
proc on /proc type proc (rw,relatime)
devpts on /dev/pts type devpts (rw,relatime,gid=5,mode=620,ptmxmode=000)
tmpfs on /dev/shm type tmpfs (rw,relatime,size=8135776k,nr_inodes=2033944,mode=777)
tmpfs on /tmp type tmpfs (rw,relatime,size=8135776k,nr_inodes=2033944)
tmpfs on /run type tmpfs (rw,nosuid,nodev,relatime,size=8135776k,nr_inodes=2033944,mode=755)
sysfs on /sys type sysfs (rw,relatime)
debugfs on /sys/kernel/debug type debugfs (rw,relatime)
pstore on /sys/fs/pstore type pstore (rw,relatime)
none on /sys/kernel/config type configfs (rw,relatime)
adb on /dev/usb-ffs/adb type functionfs (rw,relatime)
/dev/block/by-name/userdata on /userdata type ext2 (rw,nodev,noatime,nodiratime)
/dev/sda1 on /media/udisk0 type fuseblk (rw,relatime,user_id=0,group_id=0,allow_other,blksize=4096)
```text
### 2.3 Mounting the File System Partition

Create a mount folder and mount the board's file system partition for export:

```text
mkdir /mnt/rootfs
mount /dev/mmcblk0p6 /mnt/rootfs
```text
Then run `df -m` to confirm `/dev/mmcblk0p6` is mounted:

```text
root@RK3588:/mnt# df -m
Filesystem                  1M-blocks  Used Available Use% Mounted on
devtmpfs                         7796     0      7796   0% /dev
tmpfs                            7946     0      7946   0% /dev/shm
tmpfs                            7946     1      7945   1% /tmp
tmpfs                            7946     1      7945   1% /run
/dev/block/by-name/userdata    102013   290     98583   1% /userdata
/dev/sda1                       59999   160     59840   1% /media/udisk0
/dev/mmcblk0p6                  14055  3006     10432  23% /mnt/rootfs
```text
### 2.4 Creating an Image Partition on the USB Drive

Create a blank image file on the USB drive to hold the board's file system. Size it based on the `Used` column of `df -m`: here the original system uses 3006 MB; divide by 0.8 and round up: 3006 / 0.8 ≈ 3758, so `count` should be at least 3758:

```text
dd if=/dev/zero of=/media/udisk0/rootfs.img bs=1M count=3758
```text
Format the image as ext4:

```text
mkfs.ext4 -F -L linuxroot /media/udisk0/rootfs.img
```text
Create a mount folder and mount the image:

```text
mkdir /media/udisk0/rootfs
mount /media/udisk0/rootfs.img /media/udisk0/rootfs
```text
The reported image size may differ slightly from the configured size because of reserved blocks; this is normal:

```text
root@RK3588:/# df -m
Filesystem                  1M-blocks  Used Available Use% Mounted on
devtmpfs                         7796     0      7796   0% /dev
tmpfs                            7946     0      7946   0% /dev/shm
tmpfs                            7946     1      7945   1% /tmp
tmpfs                            7946     1      7945   1% /run
/dev/block/by-name/userdata    102013   290     98583   1% /userdata
/dev/sda1                       59999  3918     56082   7% /media/udisk0
/dev/mmcblk0p6                  14055  3006     10432  23% /mnt/rootfs
/dev/loop0                       3621     1      3417   1% /media/udisk0/rootfs
```text
### 2.5 Exporting the File System

If all previous commands were executed as shown, run the following to archive `/mnt/rootfs` into `/media/udisk0/rootfs`, exporting the file system to the USB drive:

```text
cd /mnt/rootfs && tar -cpf - . | (cd /media/udisk0/rootfs && tar -xpf -)
```text
When the export finishes, run `sync` to flush data to disk, then unmount the `rootfs.img` image and the USB drive in order:

```text
sync
umount /media/udisk0/rootfs
umount /media/udisk0
```text
## 3. Reflashing the Exported Image

1. You can take the exported image file to Windows and use the RK flashing tool to flash the corresponding partition directly.
2. On another development board, you can enter Recovery mode, plug in the USB drive, and write the image with `dd`:

```text
dd if=/media/udisk0/rootfs.img of=/dev/mmcblk0p6 bs=4M status=progress conv=fsync
```text
After reflashing, `df -h` shows an unexpected partition size; run `resize2fs` to reset it:

```text
root@ok3588:~# df -h
Filesystem      Size  Used Avail Use% Mounted on
/dev/root       3.6G  3.0G  391M  89% /
devtmpfs        7.7G     0  7.7G   0% /dev
tmpfs           7.8G     0  7.8G   0% /dev/shm
tmpfs           1.6G  2.4M  1.6G   1% /run
tmpfs           5.0M  4.0K  5.0M   1% /run/lock
tmpfs           7.8G     0  7.8G   0% /sys/fs/cgroup
tmpfs           7.8G   64K  7.8G   1% /tmp
/dev/mmcblk0p7  128M   12M  110M  10% /oem
/dev/mmcblk0p8  100G  290M   97G   1% /userdata
tmpfs           1.6G   36K  1.6G   1% /run/user/1000
tmpfs           1.6G     0  1.6G   0% /run/user/0
```text
```text
resize2fs /dev/mmcblk0p6
```text
For details, see the Forlinx forum knowledge base article: [http://bbs.witech.com.cn/portal.php?mod=view&aid=1408](http://bbs.witech.com.cn/portal.php?mod=view&aid=1408)

## Notes

- The rootfs and userdata partitions are separate; see the RK partition table for details. To export the userdata partition, follow the same procedure, substituting the userdata partition.
- You can also export the whole partition directly with `dd` without creating an image file first, but the resulting image is the full size of the partition, taking longer to flash and requiring more storage. This approach is not recommended unless necessary:

```text
dd if=/dev/mmcblk0p6 of=/media/udisk0/rootfs.img bs=4M status=progress conv=fsync
```text
