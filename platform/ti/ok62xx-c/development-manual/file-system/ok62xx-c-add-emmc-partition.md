# OK62xx-C Adding a New eMMC Partition

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OK62xx platforms running Linux 6.1.33. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

## Overview

This document describes how to add a new eMMC partition on OK62xx series development boards; users can refer to it for operation.

## 1. Adding a New eMMC Partition

### 1.1 Modifying the Flashing Script

Modify `update.sh` in the Ramdisk folder:

/sbin/fdisk /dev/mmcblk0 << EOF

d

2

n

p

2

172416

w

EOF

Change it to:

/sbin/fdisk /dev/mmcblk0 << EOF

d

2

n

p

2

172416

14897471

w

EOF

Note: `172416` is the starting sector and `14897471` is the ending sector; pressing Enter accepts the default value (maximum).

### 1.2 Flashing

After building, place `ramdisk.img.gz` on the flashing SD card and flash the image.

### 1.3 Logging In and Repartitioning with fdisk

```text
root@ok62xx-c:~# fdisk /dev/mmcblk0
Command (m for help): n
Partition type
Partition type
   p   primary partition (1-4)
   e   extended 
Select (default p): p
Partition number (1-4): 3
First sector (32-15269887, default 32): 14899200
Last sector, +/-sectors or +/-size{K,M,G,T,P} (14899200-15269887, default 15269887): (press Enter)
Using default value 15269887
Command (m for help): w
The partition table has been altered.
Calling ioctl() to re-read partition table
[  728.160807]  mmcblk0: p1 p2 p3
```

### 1.4 Booting from eMMC and Mounting the Partition

```text
root@OK62xx:/# mkfs.ext4 /dev/mmcblk0p3
mke2fs 1.45.7 (28-Jan-2021)
Discarding device blocks: done                            
Creating filesystem with 185344 1k blocks and 46368 inodes
Filesystem UUID: 022088fc-b884-456b-af55-f601fbd15a7f
Superblock backups stored on blocks: 
	8193, 24577, 40961, 57345, 73729
  Allocating group tables: done                            
Writing inode tables: done                            
Creating journal (4096 blocks): done
Writing superblocks and filesystem accounting information: done

root@OK62xx:/# mkdir /run/media/mmcblk0p3/
root@OK62xx:/# mount /dev/mmcblk0p3 /run/media/mmcblk0p3
```
