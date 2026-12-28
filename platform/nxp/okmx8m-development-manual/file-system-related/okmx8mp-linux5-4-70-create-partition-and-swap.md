# OKMX8MP Linux 5.4.70 Creating a Partition and a Swap Partition

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

> **Note:** Verified on the OKMX8MP platform. Other platforms and systems may refer to it and make adjustments as needed.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 31/12/2024 | V1.0 | Initial Version |

## Overview

This document describes how to create a new partition and set up a swap partition on the OKMX8MP Linux 5.4.70 system.

## 1. Introduction

This document first describes how to create a partition on the OKMX8MP. A 1 GB partition is allocated in the example below; adjust the size according to actual usage. After creating the partition, it is enabled as a swap partition.

## 2. Modification Method

### (1) Determining Free Space

```plain
root@OK8MP:~# fdisk -l
```

![](https://cdn.nlark.com/yuque/0/2024/png/43555360/1727598069965-f591bf2d-149b-4445-a21a-ab32931f8123.png)

As shown above, `/dev/mmcblk2p2` is 14.6 GB, starting at block 186752 and ending at block 30777343, for a total of 30590592 blocks. Each block is 512 bytes, so 30590592 * 512 = 14.6 GB.

```plain
root@OK8MP:~# df -h
```

![](https://cdn.nlark.com/yuque/0/2024/png/43555360/1727598049921-113c0328-2fb3-47a8-a1a0-87981d15e9b1.png)

`df -h` shows 9 GB of free space, so a 1 GB swap partition can be created.

### (2) Creating a Partition with fdisk

1 GB is 1073741824 bytes; 1073741824 / 512 = 2097152 blocks, so 30777343 - 2097152 = 28680191 is the starting block.

By default, partition creation is completed on first power-on after flashing, in `OK8MP-linux-fs/rootfs/etc/init.d/Init.sh` in the SDK; the script deletes itself after expansion. Therefore, modify this script in the SDK and repackage the image. The modified form below creates partition 3 with a size of 1 GB.

![](https://cdn.nlark.com/yuque/0/2024/png/43555360/1727604199333-19ce4702-6271-42c4-ae1d-796a56dae5b6.png)

Main `fdisk` parameters:

`d`: delete a partition

`n`: create a partition

`p`: create a primary partition

`w`: save to the partition table

Repackage and flash, then boot the development board and query the partitions; an additional `/dev/mmcblk2p3` partition of 1 GB is present.

![](https://cdn.nlark.com/yuque/0/2024/png/43555360/1727605044730-2cecd414-0570-4eaf-b61a-ee9af454c2f2.png)

### (3) Enabling the Swap Partition

Format the newly created `mmcblk2p3` partition as swap:

```plain
root@OK8MP:~# mkswap /dev/mmcblk2p3
mkswap: /dev/mmcblk2p3: warning: wiping old swap signature.
Setting up swapspace version 1, size = 1024 MiB (1073737728 bytes)
no label, UUID=5d21918f-f855-4736-be0d-f682476d175e
```

Enable the swap partition:

```plain
root@OK8MP:~# swapon /dev/mmcblk2p3
[  278.973887] Adding 1048572k swap on /dev/mmcblk2p3.  Priority:-2 extents:1 across:1048572k SS
```

## 3. Test Method

Enter `free` in the terminal to see the allocated swap partition:

```plain
root@OK8MP:~# free -h
              total        used        free      shared  buff/cache   available
Mem:          3.7Gi       405Mi       3.1Gi        21Mi       286Mi       3.2Gi
Swap:         1.0Gi          0B       1.0Gi
```

## FAQ

To mount the swap partition permanently:

Edit `/etc/fstab` and add `/dev/mmcblk2p3 none swap sw 0 0`.

![](https://cdn.nlark.com/yuque/0/2024/png/43555360/1727605478010-7cbe82b2-a1c3-4deb-acc9-e57e228ee79a.png)
