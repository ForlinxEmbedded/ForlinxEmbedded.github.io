# OK3568 5.10.160 Buildroot Different Mount Paths for USB Drives of Different Formats

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 31/10/2024 | V1.0 | Initial release |

## Overview

FAT32 USB flash disk will be mounted under/mnt or/media, while NTFS will be mounted under/run/media. This problem can be solved by deleting USB mount and mounting all USB flash disks under/run/media directory.

1. Introduction
FAT32 USB flash disk will be mounted under/mnt or/media, while NTFS will be mounted under/run/media. This problem can be solved by deleting USB mount and mounting all USB flash disks under/run/media directory.

# 2. Modification Method
## 2.1 Method 1
Operating directly on the development board:

Use `rm -rf /etc/usbmount/` to delete the /etc/usbmount/ folder.

## 2.2 Method 2
Mount Ok3568-linux-source/output/rootfs/rootfs.ext2 to make modifications:

Mount OK3568-linux-source/output/rootfs/rootfs.ext2

Create a target folder in the same directory.

```plain
forlinx@ubuntu:~$ mkdir target
```

Mount rootfs.ext2

```plain
forlinx@ubuntu:~$ sudo mount rootfs.ext2 ./target
```

Navigate to target/etc and delete the usbmount folder.

```plain
forlinx@ubuntu:~$ cd target/etc
forlinx@ubuntu:~$ rm -rf usbmount/
```

Unmont rootfs.ext2

```plain
forlinx@ubuntu:~$ sudo umount target
```

Step-by-step flash the rootfs.ext2 file to the development board.

## 2.3 Method 3
Modify the configuration file located at OK3568-linux-sdk5.10/buildroot/configs/rockchip/base/base.config.

Set `BR2_PACKAGE_USBMOUNT=n`.

Recompile the file system separately. Step-by-step flash the OK3568-linux-source/output/rootfs/rootfs.ext2 file to the development board.

#
