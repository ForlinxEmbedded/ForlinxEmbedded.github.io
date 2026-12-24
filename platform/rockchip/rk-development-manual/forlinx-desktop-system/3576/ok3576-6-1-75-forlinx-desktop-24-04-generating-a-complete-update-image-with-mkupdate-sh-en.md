# OK3576 6.1.75 Forlinx Desktop 24.04 Generating a Complete Update Image with mkupdate.sh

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

Generating a complete update image with `mkupdate.sh` on OK3576 6.1.75 Forlinx Desktop 24.04.

**Prerequisite:** Build the SDK completely at least once before using the method below; otherwise the following paths may not exist.

## 1. Locating the Images

```text
yangcf@ade5babd7ef3:~/lzr/OK3576_linux_source/tools/linux/Linux_Pack_Firmware/rockdev/Image$ ls -ll
total 4
lrwxrwxrwx 1 yangcf yangcf  25 Oct 26 09:02 boot.img -> ../../kernel-6.1/boot.img
lrwxrwxrwx 1 yangcf yangcf  44 Oct 26 09:01 MiniLoaderAll.bin -> ../../u-boot/rk3576_spl_loader_v1.05.105.bin
lrwxrwxrwx 1 yangcf yangcf  11 Oct 21 14:32 misc.img -> ../misc.img
lrwxrwxrwx 1 yangcf yangcf  22 Oct 21 14:39 oem.img -> ../extra-parts/oem.img
-rw-rw-r-- 1 yangcf yangcf 225 Oct 26 09:35 package-file
lrwxrwxrwx 1 yangcf yangcf  49 Oct 21 14:39 parameter.txt -> ../../device/rockchip/.chips/ok3576/parameter.txt
lrwxrwxrwx 1 yangcf yangcf  23 Oct 21 14:39 recovery.img -> ../recovery/ramboot.img
lrwxrwxrwx 1 yangcf yangcf  57 Oct 21 14:39 rootfs.img -> ../../buildroot/output/rockchip_ok3576/images/rootfs.ext2
lrwxrwxrwx 1 yangcf yangcf  22 Oct 26 09:01 uboot.img -> ../../u-boot/uboot.img
lrwxrwxrwx 1 yangcf yangcf  26 Oct 21 14:40 update.img -> ../update/Image/update.img
lrwxrwxrwx 1 yangcf yangcf  27 Oct 21 14:39 userdata.img -> ../extra-parts/userdata.img
```text
## 2. Collecting the Images to Package

Copy all images referenced by the symlinks above (except `update.img`) into `OK3576_linux_source/tools/linux/Linux_Pack_Firmware/rockdev`:

```text
yangcf@ade5babd7ef3:~/lzr/OK3576_linux_source/tools/linux/Linux_Pack_Firmware/rockdev$ ls |grep img
boot.img
misc.img
oem.img
recovery.img
rootfs.img
uboot.img
update.img
userdata.img
```text
In addition, copy `package-file` and the `bin` file into `rockdev`, then run `rk3576-mkupdate.sh` from the `rockdev` directory.

If you get a `Create new image file failed` error, run the script with `sudo`:

```text
********rkImageMaker ver 2.23********
Generating new image, please wait...
Error:Create new image file failed!
Press any key to quit:

yangcf@ade5babd7ef3:~/lzr/OK3576_linux_source/tools/linux/Linux_Pack_Firmware/rockdev$ sudo ./rk3576-mkupdate.sh
start to make update.img...
Android Firmware Package Tool v2.27
------ PACKAGE ------
Add file: ./package-file
package-file,Add file: ./package-file done,offset=0x800,size=0xe1,userspace=0x1
Add file: ./parameter.txt
parameter,Add file: ./parameter.txt done,offset=0x1000,size=0x228,userspace=0x1,flash_address=0x00000000
Add file: ./MiniLoaderAll.bin
bootloader,Add file: ./MiniLoaderAll.bin done,offset=0x1800,size=0xb81f9,userspace=0x171
Add file: ./uboot.img
uboot,Add file: ./uboot.img done,offset=0xba000,size=0x400000,userspace=0x800,flash_address=0x00004000
Add file: ./misc.img
misc,Add file: ./misc.img done,offset=0x4ba000,size=0xc000,userspace=0x18,flash_address=0x00006000
Add file: ./boot.img
boot,Add file: ./boot.img done,offset=0x4c6000,size=0x24cb600,userspace=0x4997,flash_address=0x00008000
Add file: ./recovery.img
recovery,Add file: ./recovery.img done,offset=0x2991800,size=0xd71a600,userspace=0x1ae35,flash_address=0x00028000
Add file: ./rootfs.img
rootfs,Add file: ./rootfs.img done,offset=0x100ac000,size=0x2191c0000,userspace=0x432380,flash_address=0x000b8000
Add file: ./oem.img
oem,Add file: ./oem.img done,offset=0x22926c000,size=0x11ef000,userspace=0x23de,flash_address=0x01cb8000
Add file: ./userdata.img
userdata,Add file: ./userdata.img done,offset=0x22a45b000,size=0xc259000,userspace=0x184b2,flash_address=0x01cf8000
Add CRC...
Make firmware OK!
------ OK ------
********rkImageMaker ver 2.23********
Generating new image, please wait...
Writing head info...
Writing boot file...
Writing firmware...
Generating MD5 data...
MD5 data generated successfully!
New image generated successfully!
Making ./Image/update.img OK.
```text
## 3. Output Location

The complete update image is generated at `OK3576_linux_source/tools/linux/Linux_Pack_Firmware/rockdev/update.img`.
