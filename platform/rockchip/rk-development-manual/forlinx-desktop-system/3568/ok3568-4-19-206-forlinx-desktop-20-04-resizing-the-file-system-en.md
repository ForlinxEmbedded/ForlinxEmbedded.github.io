# OK3568 4.19.206 Forlinx Desktop 20.04 Resizing the File System

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/12/2026 | V1.0 | Initial release |


## Scope

This document applies primarily to the Forlinx OK3568-C platform running Linux 4.19.206. Other platforms may use it as a reference, but differences exist and customers should adapt the steps to their own systems.

## Resizing the File System

**Method 1:**

The `resize2fs` command resizes an ext file system. It can grow or shrink an unmounted file system; for a mounted file system it can grow it, provided the kernel supports online resizing.

```text
root@ok3568:# resize2fs /dev/mmcblk0p8
```text
**Method 2:**

First, unpack the source code. OK3568 is flashed as a single `update.img`, so changing partitions requires rebuilding the image.

Open `OK3568-linux-source/ubuntu-20.04/parameter.txt` in the source tree:

```text
CMDLINE: mtdparts=rk29xxnand:0x00002000@0x00004000(uboot),0x00002000@0x00006000(misc),0x00010000@0x00008000(boot),0x00010000@0x00018000(recovery),0x00010000@0x00028000(backup),0x01800000@0x00038000(rootfs),0x00040000@0x01838000(oem),-@0x01878000(userdata:grow)
```text
Notes:

1. The format is `partition size + @ + start address`.
2. When changing a partition size, you must also update the start address of the following partition, and so on.
3. The start address of the next partition equals the previous partition's start address plus its size.

Example using `uboot`: the value before `@` is the partition size, and the value after `@` is the start address. The next partition's start address is the previous start address plus its size. Each block is 512 bytes.

```text
0x00002000 * 512 byte = 8192 * 512 byte = 4,194,304 byte
4,194,304 / 1024 = 4096 KB
4096 / 1024 = 4 MB
```text
So the `uboot` partition size is 4 MB.

> **Note:** After changing a partition size, update the start addresses of all subsequent partitions accordingly.
