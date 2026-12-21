# RK Series Development Boards Custom File System Partition Sizes

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 31/10/2025 | V1.0 | Initial release |

## Overview

This manual describes how to use the partition table of Forlinx RK series products, including changing partition sizes, adding partitions, and deleting partitions.

## Requirements Background

In the current source code, the root directory has a fixed size and the remaining space is automatically assigned to the userdata partition. To meet requirements such as allocating all available space to the root directory or adding your own partitions, this manual provides a complete method for modifying the partition table so that you can adjust it to suit your needs.

## 1. Understanding the Partition Table

Take the RK3562 partition table as an example:

```text
forlinx@ubuntu:~/work/OK3562-linux-source$ vi device/forlinx/.chips/ok3562/parameter-buildroot-fit.txt
[...]
CMDLINE: mtdparts=:0x00002000@0x00004000(uboot),0x00002000@0x00006000(misc),0x00020000@0x00008000(boot),0x00040000@0x00028000(recovery),0x00010000@0x00068000(backup),0x00c00000@0x00078000(rootfs),0x00040000@0x00c78000(oem),0x00002000@0x00cb8000(amp),-@0x00cba000(userdata:grow)
[...]
```

The value to the left of @ is the partition size, and the value to the right is the start address in eMMC:

| Partition Name | Start Address | Partition Size |
| :---: | :---: | :---: |
| uboot | 0x00004000 | 0x00002000 |
| misc | 0x00006000 | 0x00002000 |
| boot | 0x00008000 | 0x00020000 |
| recovery | 0x00028000 | 0x00040000 |
| backup | 0x00068000 | 0x00010000 |
| rootfs | 0x00078000 | 0x00c00000 |
| oem | 0x00c78000 | 0x00040000 |
| amp | 0x00CB8000 | 0x00002000 |
| userdata | 0x00CBA000 | All remaining space |

Taking the first two partitions as an example: the uboot partition starts at 0x00004000 with a size of 0x00002000. Therefore, the start address of the next partition, misc, is the uboot start address plus the uboot size: 0x00004000 + 0x00002000 = 0x00006000.

Partition sizes in the partition table are hexadecimal, while the sizes displayed after flashing to the development board are decimal, so you need to convert between them.

## 2. Modifying the Partition Table

**Note: The last partition must be marked with `:grow` inside its parentheses.**

### 2.1 Fixing the userdata Size and Assigning All Remaining Space to the Root Partition

The current partition order is rootfs, oem, amp, userdata. Since userdata is last, all remaining space is assigned to it. To assign the remaining space to rootfs instead, move rootfs to the end.

The following example fixes userdata at 1 GB and moves rootfs to the end:

```text
[...]
CMDLINE: mtdparts=:0x00002000@0x00004000(uboot),0x00002000@0x00006000(misc),0x00020000@0x00008000(boot),0x00040000@0x00028000(recovery),0x00010000@0x00068000(backup),0x00040000@0x00078000(oem),0x00002000@0x000b8000(amp),0x00200000@0x000ba000(userdata),-@0x002ba000(rootfs:grow)
[...]
```

After modifying and saving the partition table, perform a full build:

```text
forlinx@ubuntu:~/work/OK3562-linux-source$ ./build.sh all
```

Flash the device with the generated `update.img`.

### 2.2 Adding a New Partition

The following example adds a `test` partition to the RK3562. By default, the new partition is placed before userdata:

```text
[...]
// Add the test partition 0x00100000@0x00cba000(test) and change userdata to -@0x00dba000(userdata:grow).
CMDLINE: mtdparts=:0x00002000@0x00004000(uboot),0x00002000@0x00006000(misc),0x00020000@0x00008000(boot),0x00040000@0x00028000(recovery),0x00010000@0x00068000(backup),0x00c00000@0x00078000(rootfs),0x00040000@0x00c78000(oem),0x00002000@0x00cb8000(amp),0x00100000@0x00cba000(test),-@0x00dba000(userdata:grow)
[...]
```

After modifying and saving the partition table, perform a full build:

```text
forlinx@ubuntu:~/work/OK3562-linux-source$ ./build.sh all
```

Flash the device with the generated `update.img`.

### 2.3 Deleting the oem and userdata Partitions

To delete the last few partitions, you must modify both the partition table and the contents of the rootfs image.

1. Modify the partition table to delete the last few partitions:

```text
[...]
CMDLINE: mtdparts=:0x00002000@0x00004000(uboot),0x00002000@0x00006000(misc),0x00020000@0x00008000(boot),0x00040000@0x00028000(recovery),0x00010000@0x00068000(backup),-@0x00078000(rootfs:grow)
[...]
```

After modifying and saving the partition table, perform a full build:

```text
forlinx@ubuntu:~/work/OK3562-linux-source$ ./build.sh all
```

2. Mount and modify the contents of `rootfs.img`:

```text
forlinx@ubuntu:~/work/OK3562-linux-source$ cd rockdev
forlinx@ubuntu:~/work/OK3562-linux-source/rockdev$ mkdir rootfs
forlinx@ubuntu:~/work/OK3562-linux-source/rockdev$ sudo mount board-rootfs.ext4 rootfs
[sudo] password for forlinx: forlinx        # Enter the password; nothing is displayed.
forlinx@ubuntu:~/work/OK3562-linux-source/rockdev$ sudo vi rootfs/etc/fstab

# Comment out the following lines:
PARTLABEL=oem       /oem        ext4    defaults    0 2
PARTLABEL=userdata  /userdata   ext4    defaults    0 2

forlinx@ubuntu:~/work/OK3562-linux-source/rockdev$ sudo umount rootfs
forlinx@ubuntu:~/work/OK3562-linux-source/rockdev$ rm -rf rootfs/
```

3. Repackage the image to generate `update.img`:

```text
forlinx@ubuntu:~/work/OK3562-linux-source$ ./build.sh updateimg
```

Flash the newly generated image and verify the result.
