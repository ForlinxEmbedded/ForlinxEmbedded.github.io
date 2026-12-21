# OK3568 5.10.160 Buildroot Different Mount Paths for USB Drives with Different Filesystems

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 31/10/2024 | V1.0 | Initial release |

## 1. Overview
A USB drive formatted as FAT32 is mounted under `/mnt` or `/media`, while an NTFS-formatted drive is mounted under `/run/media`. This document describes how to remove `usbmount` so that all USB drives are mounted under `/run/media`.

## 2. Modification Methods

### 2.1 Method 1: Modify the Board Directly
On the development board, run:

```text
rm -rf /etc/usbmount/
```

### 2.2 Method 2: Mount and Modify rootfs.ext2
Mount `OK3568-linux-source/output/rootfs/rootfs.ext2` on the host. Create a `target` directory in the same location:

```text
forlinx@ubuntu:~$ mkdir target
```

Mount `rootfs.ext2`:

```text
forlinx@ubuntu:~$ sudo mount rootfs.ext2 ./target
```

Change to `target/etc` and delete the `usbmount` directory:

```text
forlinx@ubuntu:~$ cd target/etc
forlinx@ubuntu:~$ rm -rf usbmount/
```

Unmount `rootfs.ext2`:

```text
forlinx@ubuntu:~$ sudo umount target
```

Flash `rootfs.ext2` to the board separately.

### 2.3 Method 3: Change the Buildroot Configuration
Modify `OK3568-linux-sdk5.10/buildroot/configs/rockchip/base/base.config`:

```text
BR2_PACKAGE_USBMOUNT=n
```

Rebuild the filesystem separately and flash `OK3568-linux-source/output/rootfs/rootfs.ext2` to the board.
