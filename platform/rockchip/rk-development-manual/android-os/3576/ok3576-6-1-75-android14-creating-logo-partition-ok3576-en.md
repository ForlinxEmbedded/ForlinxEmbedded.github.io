# OK3576 6.1.75 Android 14 Creating a Logo Partition

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 27/03/2025 | V1.0 | Initial release |

## Overview

This guide describes how to create a logo partition on OK3576 Android 14 for modifying the boot logo in user space.

**Note:** this solution is based on OK3576-C Android 14 user materials R1. Because the U-Boot source code is not open source, this guide directly provides a prebuilt `uboot.img`. If you later update to other versions of the user materials, verify first before using.

## Related Attachments

The attachment contains the modified `uboot.img` for OK3568 6.1.75 Android 14.

[Related materials.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2025/rar/45471242/1743048215555-479ed517-1690-4f6b-aa40-29b18e9b0663.rar)

## Modifying the Partition Table

Replace the `uboot.img` in the attachment with the file of the same name in the source `u-boot` directory.

Modify the `mk` file according to the patch as follows, then rebuild with `build.sh`; a logo partition will appear in the partition table.

> `device/rockchip/common/build/rockchip/RebuildParameter.mk`

```diff
--- a/device/rockchip/common/build/rockchip/RebuildParameter.mk
+++ b/device/rockchip/common/build/rockchip/RebuildParameter.mk
@@ -5,7 +5,7 @@ $(info build parameter.txt with $(PRODUCT_PARAMETER_TEMPLATE)....)
 ifeq ($(strip $(BOARD_USES_AB_IMAGE)), true)
 partition_list := security:4M,uboot_a:4M,trust_a:4M,misc:4M
 else
-partition_list := security:4M,uboot:4M,trust:4M,misc:4M
+partition_list := security:4M,uboot:4M,logo:4M,trust:4M,misc:4M
 endif # BOARD_USES_AB_IMAGE

 ifeq ($(strip $(BOARD_USES_AB_IMAGE)), true)
```

The Android partition table is automatically generated at build time. Check it; compared with before, the generated partition has an additional `logo` partition.

> `out/target/product/ok3576_c/parameter.txt`

```plain
CMDLINE:mtdparts=rk29xxnand:0x00002000@0x00002000(security),0x00002000@0x00004000(uboot),0x00002000@0x00006000(logo),0x00002000@0x00008000(trust),
```

## Using the Logo Partition

Flash the `update.img` image built after modifying the partition table. If the logo partition was not created successfully, no logo-related link can be found.

```shell
ok3576_c:/ $ ls -l /dev/block/by-name/logo
lrwxrwxrwx 1 root root 20 1970-01-01 08:00 /dev/block/by-name/logo -> /dev/block/mmcblk0p3
```

## Packaging logo.img

In the development environment, directly use the BMP-format logo in the source code for testing (or another 24-bit-depth BMP image). Enter the `kernel-6.1` directory of the source code and run the following command (align two logos to 512 and package them into `logo.img`). Alternatively, you can put the BMP image on the development board and run the relevant commands to package `logo.img`.

## Direct Replacement and Testing on the Board

Transfer `logo.img` to the development board via a USB drive, TF card, or other medium, or directly via ADB. The following uses ADB.

(1) Connect the host and the board's `typec0` port with a USB Type-C cable, and run the following commands in sequence to check and obtain root privileges.

```shell
cat logo.bmp > logo.img && truncate -s %512 logo.img && cat logo_kernel.bmp >> logo.img
```

(2) Transfer `boot.img` to the `/data` directory of the development board.

```plain
adb devices				//Check whether the ADB device is detected
adb root				//Get root permission
```

(3) Obtain privileges through the board's debug serial port, then enter the `/data` directory and write `boot.img` to the logo partition.

```plain
adb push logo.img /data
```

Reboot for verification.

## Replacing During update.img Build

No `logo.img` is generated during the image build, so place the packaged `logo.img` in the `kernel-6.1` directory of the source code, modify the packaging script `mkimage.sh` in the source directory, and add a line of commands for the `logo.img` partition. At the end, the script copies the images in the path and packages them.

> `mkimage.sh`

```plain
su													//Get serial-port permissions
dd if=logo.img of=/dev/block/by-name/logo			//Write logo.img to the logo partition
```

After confirming the script is modified correctly and the required `logo.img` is stored in the `kernel-6.1` directory of the source path, you can run the build and packaging command. Finally, flash the packaged `update.img` to the development board to verify the boot logo.

```diff
--- a/device/rockchip/common/mkimage.sh
+++ b/device/rockchip/common/mkimage.sh
@@ -109,6 +109,7 @@ copy_images_from_out vendor_boot-debug.img
 copy_images_from_out recovery.img
 copy_images_from_out super.img
 copy_images $OUT/userdata.img $IMAGE_PATH/data.img
+copy_images kernel-6.1/logo.img $IMAGE_PATH/logo.img

 if [ ! "$PRODUCT_USE_DYNAMIC_PARTITIONS" = "true" ]; then
 copy_images_from_out system.img
```

After confirming the script is modified correctly and the required `logo.img` is stored in the `kernel-6.1` directory of the source path, you can run the build and packaging command. Finally, flash the packaged `update.img` to the development board to verify the boot logo.
