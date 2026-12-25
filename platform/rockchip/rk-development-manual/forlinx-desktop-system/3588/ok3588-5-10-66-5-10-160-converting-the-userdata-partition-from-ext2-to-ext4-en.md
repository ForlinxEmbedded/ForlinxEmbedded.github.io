# OK3588 5.10.66 / 5.10.160 Converting the userdata Partition from ext2 to ext4

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.


## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 08/12/2026 | V1.0 | Initial release |

## Overview

1. As Rockchip user data versions continue to evolve, the partition table and the file system formats of partitions have changed.
2. In older versions (before 6.1.118), the `oem` and `userdata` partitions used the ext2 file system. Many customers store logs under `/userdata/`. If power is lost during a write, the next reboot may enter emergency mode.

## Cause
1. As Rockchip user data versions continue to evolve, the partition table and the file system formats of partitions have changed.
2. In older versions (before 6.1.118), the `oem` and `userdata` partitions used the ext2 file system. Many customers store logs under `/userdata/`. If power is lost during a write, file system metadata is very likely to be corrupted. Because ext2 has no journal, the next reboot may enter emergency mode or produce the error shown below.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-66-5-10-160-converting-the-userdata-partition-from-ext2-to-ext4-en/d25_img001.png)

In this case, you can modify the source code to change these two partitions to the ext4 file system.

## 1. Linux System
Edit `sdk/buildroot/board/forlinx/ok3588/fs-overlay-recovery/etc/fstab` and `sdk/device/forlinx/ok3588/BoardConfig-linuxfs-ok3588.mk`.

```shell
diff --git a/buildroot/board/forlinx/ok3588/fs-overlay-recovery/etc/fstab b/buildroot/board/forlinx/ok3588/fs-overlay-recovery/etc/fstab
index 17c4155c8..c891e3df8 100644
--- a/buildroot/board/forlinx/ok3588/fs-overlay-recovery/etc/fstab
+++ b/buildroot/board/forlinx/ok3588/fs-overlay-recovery/etc/fstab
@@ -8,6 +8,6 @@ tmpfs                           /run                    tmpfs           mode=0755,nosuid,nodev  0       0
 sysfs                          /sys                    sysfs           defaults                0       0
 debugfs                                /sys/kernel/debug       debugfs defaults        0 0
 pstore                         /sys/fs/pstore  pstore  defaults        0 0
-PARTLABEL=oem          /oem    ext2    defaults        0 2
-PARTLABEL=userdata     /userdata       ext2    defaults        0 2
+PARTLABEL=oem          /oem    ext4    defaults        0 2
+PARTLABEL=userdata     /userdata       ext4    defaults        0 2
 /dev/mmcblk1p1  /mnt/sdcard            ntfs    defaults    0   0
diff --git a/device/forlinx/ok3588/BoardConfig-linuxfs-ok3588.mk b/device/forlinx/ok3588/BoardConfig-linuxfs-ok3588.mk
index 0d0b5b4b1..89bec5f74 100755
--- a/device/forlinx/ok3588/BoardConfig-linuxfs-ok3588.mk
+++ b/device/forlinx/ok3588/BoardConfig-linuxfs-ok3588.mk
@@ -51,8 +51,8 @@ export RK_ROOTFS_IMG=rockdev/rootfs.${RK_ROOTFS_TYPE}
 export RK_RAMBOOT_TYPE=
 # <dev>:<mount point>:<fs type>:<mount flags>:<source dir>:<image size(M|K|auto)>:[options]
 export RK_EXTRA_PARTITIONS=" \
-       oem:/oem:ext2:defaults:oem_normal:auto:resize
-       userdata:/userdata:ext2:defaults:userdata_normal:auto:resize
+       oem:/oem:ext4:defaults:oem_normal:auto:resize
+       userdata:/userdata:ext4:defaults:userdata_normal:auto:resize
 "
 # OEM build on buildroot
 #export RK_OEM_BUILDIN_BUILDROOT=YES

```

## 2. Ubuntu System
For Ubuntu, there are two parts to modify.

### Modifying the File System Image
First mount `sdk/ubuntu/jammy-rootfs.img`,

```shell
forlinx@ubuntu:~/3588/3588_5.10.209/OK3588-linux-source/ubuntu$ sudo mount jammy-rootfs.img aa/
forlinx@ubuntu:~/3588/3588_5.10.209/OK3588-linux-source/ubuntu$ cd aa
forlinx@ubuntu:~/3588/3588_5.10.209/OK3588-linux-source/ubuntu/aa$ sudo chroot ./
```

Edit the `/etc/fstab` file

```shell
@@ -8,6 +8,6 @@ tmpfs                           /run                    tmpfs           mode=0755,nosuid,nodev  0       0
 sysfs                          /sys                    sysfs           defaults                0       0
 debugfs                                /sys/kernel/debug       debugfs defaults        0 0
 pstore                         /sys/fs/pstore  pstore  defaults        0 0
-PARTLABEL=oem          /oem    ext2    defaults        0 2
-PARTLABEL=userdata     /userdata       ext2    defaults        0 2
+PARTLABEL=oem          /oem    ext4    defaults        0 2
+PARTLABEL=userdata     /userdata       ext4    defaults        0 2
 /dev/mmcblk1p1  /mnt/sdcard            ntfs    defaults    0   0
```

### Modifying the Source Code
Edit `sdk/device/forlinx/ok3588/BoardConfig-linuxfs-ok3588.mk`

```shell
diff --git a/device/forlinx/ok3588/BoardConfig-ubuntu-ok3588.mk b/device/forlinx/ok3588/BoardConfig-ubuntu-ok3588.mk
index 0d0b5b4b1..89bec5f74 100755
--- a/device/forlinx/ok3588/BoardConfig-linuxfs-ok3588.mk
+++ b/device/forlinx/ok3588/BoardConfig-linuxfs-ok3588.mk
@@ -51,8 +51,8 @@ export RK_ROOTFS_IMG=rockdev/rootfs.${RK_ROOTFS_TYPE}
 export RK_RAMBOOT_TYPE=
 # <dev>:<mount point>:<fs type>:<mount flags>:<source dir>:<image size(M|K|auto)>:[options]
 export RK_EXTRA_PARTITIONS=" \
-       oem:/oem:ext2:defaults:oem_normal:auto:resize
-       userdata:/userdata:ext2:defaults:userdata_normal:auto:resize
+       oem:/oem:ext4:defaults:oem_normal:auto:resize
+       userdata:/userdata:ext4:defaults:userdata_normal:auto:resize
 "
 # OEM build on buildroot
 #export RK_OEM_BUILDIN_BUILDROOT=YES
```


After making the changes, you must perform a **full build** of the image for them to take effect.
