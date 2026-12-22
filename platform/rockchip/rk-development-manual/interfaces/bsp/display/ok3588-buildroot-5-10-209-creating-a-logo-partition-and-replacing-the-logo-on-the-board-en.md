# OK3588 Buildroot 5.10.209 Creating a Logo Partition and Replacing the Logo on the Board

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 13/11/2026 | V1.0 | Initial release |

## Attachments

[uboot.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/60826624/1794799939457-69c80a2f-62e5-4ed0-a497-fb29b73906a2.zip)

[001-device_parameter_Add_a_logo_section.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2026/patch/60826624/1794799948840-4643fb35-efbe-4032-b49a-0b4aac91dfbd.patch)

## Overview

The traditional way to change the development board's boot logo requires recompiling the kernel. This manual reserves a dedicated logo partition in storage, allowing users to update the logo image file directly in the filesystem, improving development and debugging efficiency.

## Modifying the Partition Table

Modify `device/rockchip/rk3588/parameter.txt` and add the `0x00002000@0x01cb8000(logo)` partition.

The example below creates a 4 MB partition at `/dev/mmcblk0p8`; the location and size can be modified according to actual requirements and image size.

```bash
CMDLINE: mtdparts=:0x00002000@0x00004000(uboot),0x00002000@0x00006000(misc),0x00020000@0x00008000(boot),0x00040000@0x00028000(recovery),0x00010000@0x00068000(backup),0x01c00000@0x00078000(rootfs),0x00040000@0x01c78000(oem),0x00002000@0x01cb8000(logo),-@0x01cbA000(userdata:grow)
```

After modification, save and run a full build with `./build.sh`, then flash `output/update/Image/update.img` to the board.

The partition modification method is:

1. The partition format is: partition size + @ + starting address.

2. When modifying a partition size, note that changing one partition requires correspondingly changing the starting address of the next partition, and so on.

3. The starting address of the next partition equals the starting address of the previous partition plus its size; each block is 512 bytes.

Example for U-Boot:

0x00002000 * 512 bytes = 8192 * 512 bytes = 4,194,304 bytes

4,194,304 / 1024 = 4096 KB

4096 / 1024 = 4 MB

So the U-Boot size is set to 4 MB.

## Updating the U-Boot Image

Because the U-Boot source of OK3588 is not open source, the modified `uboot.img` is provided (see attachment). U-Boot is based on the Linux 5.10.209 SDK.

Flash `uboot.img` to the board separately.

## Querying the Logo Partition

Check the link related to the logo partition. If it cannot be found, check whether the partition table modification is correct.

```bash
ls -l /dev/block/by-name/logo
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-creating-logo-partition-en/1794449872196_c4784728_1e3c_4c20_9d1b_c7feb687d7cd.png)

```bash

root@ok3588-buildroot:/# fdisk -l
Found valid GPT with protective MBR; using GPT

Disk /dev/mmcblk0: 60620800 sectors,  928M
Logical sector size: 512
Disk identifier (GUID): 76790000-0000-4703-8000-2ec100002def
Partition table holds up to 128 entries
First usable sector is 34, last usable sector is 60620766

Number  Start (sector)    End (sector)  Size Name
     1           16384           24575 4096K uboot
     2           24576           32767 4096K misc
     3           32768          163839 64.0M boot
     4          163840          425983  128M recovery
     5          425984          491519 32.0M backup
     6          491520        29851647 14.0G rootfs
     7        29851648        30113791  128M oem
     8        30113792        30121983 4096K logo
     9        30121984        60620766 14.5G userdata
root@ok3588-buildroot:/#
```

## Generating the Logo Image

The correct logo output format:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-creating-logo-partition-en/1794532013927_26ff08b9_1487_44b8_9f91_601dbf1ca673.png)

The example image resolution is 480x272 (the resolution can differ), with a bit depth of 24 (the bit depth must be the same).

Incorrect output:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-creating-logo-partition-en/1794529560260_d931d9b0_6f7c_426b_98b8_ad310f017ad7.png)

Note: the following command can be used to convert the image format (optional):

```bash
sudo apt install imagemagick-6.q16
convert 1.png -resize 480x272! -type TrueColor -compress None logo.bmp
```

Transfer the generated logo image to the board.

## Updating the Logo on the Board

Replacing the custom boot logo:

```bash
root@ok3588-buildroot:/# mkdir logo  # create a directory and transfer the logo into it
root@ok3588-buildroot:/# cd logo/
root@ok3588-buildroot:/logo# ls
logo.bmp  logo_kernel.bmp

# generate the logo image
root@ok3588-buildroot:/logo# cat logo.bmp > logo.img && truncate -s %512 logo.img && cat logo_kernel.bmp >> logo.img
root@ok3588-buildroot:/logo# ls
logo.bmp  logo.img  logo_kernel.bmp

# write the logo image into the logo partition
root@ok3588-buildroot:/logo# ls -l /dev/block/by-name/logo
lrwxrwxrwx 1 root root 15 Nov 13 09:05 /dev/block/by-name/logo -> ../../mmcblk0p8
root@ok3588-buildroot:/logo# dd if=logo.img of=/dev/mmcblk0p8
1531+1 records in
1531+1 records out
784010 bytes (784 kB, 766 KiB) copied, 0.0547967 s, 14.3 MB/s

# md5 check to verify the write was correct
root@ok3588-buildroot:/logo# dd if=/dev/mmcblk0p8 iflag=direct | head -c 784010 | md5sum
c1025ef74c3c2d8f4d0640c198b86cc4  -
root@ok3588-buildroot:/logo# md5sum logo.img
c1025ef74c3c2d8f4d0640c198b86cc4  logo.img

# data sync
root@ok3588-buildroot:/logo# sync
root@ok3588-buildroot:/logo#

# reboot
root@ok3588-buildroot:/logo# reboot
# you can see the logo has been replaced
```

Example operation:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-creating-logo-partition-en/1794532183472_9524b44d_5dbe_4cbc_b188_c6e4823e7b2f.png)
