# OK3588 5.10.66 Android 12 Creating a Logo Partition

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 19/02/2025 | V1.0 | Initial release |

## Overview

This guide describes how to create a logo partition on OK3588 5.10.66 Android 12.

U-Boot already has the relevant interface for identifying the logo partition, so you only need to create another partition in the partition table; subsequently, the boot logo will be loaded through the logo partition.

## Modifying the Partition Table

Modify the `mk` file as shown below, then build with the `forlinx.sh` script; a logo partition will appear in the partition table.

> `device/rockchip/common/build/rockchip/RebuildParameter.mk`

```shell
ifeq ($(strip $(BOARD_USES_AB_IMAGE)), true)
    partition_list := security:4M,uboot_a:4M,trust_a:4M,misc:4M
else
    partition_list := security:4M,uboot:4M,logo:4M,trust:4M,misc:4M
endif # BOARD_USES_AB_IMAGE
```

The Android partition table is automatically generated at build time. Check it; compared with before, the generated partition has an additional `logo` partition.

> `out/target/product/ok3588_c/parameter.txt`

```shell
CMDLINE:mtdparts=rk29xxnand:0x00002000@0x00002000(security),0x00002000@0x00004000(uboot),0x00002000@0x00006000(logo),0x00002000@0x00008000(trust)
```

Note: if `logo.img` is larger than the logo partition size, adjust the value in `RebuildParameter.mk` to change the logo partition size.

## Using the Logo Partition

Flash the `update.img` image built after modifying the partition table. If the logo partition was not created successfully, no logo-related link can be found.

```shell
console:/ # ls -l /dev/block/by-name/logo
lrwxrwxrwx 1 root root 20 2024-11-29 16:49 /dev/block/by-name/logo -> /dev/block/mmcblk0p3
```

### Packaging logo.img

In the development environment, directly use the BMP-format logo in the source code for testing (or another 24-bit-depth BMP image). Enter the `kernel-5.10` directory of the source code and run the following command (align two logos to 512 and package them into `logo.img`). Alternatively, you can put the BMP image on the development board and run the relevant commands to package `logo.img`.

```shell
cat logo.bmp > logo.img && truncate -s %512 logo.img && cat logo_kernel.bmp >> logo.img
```

### Direct Replacement and Testing on the Board

Transfer `logo.img` to the development board via a USB drive, TF card, or other medium, or directly via ADB. The following uses ADB.

(1) Connect the host and the board's `typec0` port with a USB Type-C cable, and run the following commands in sequence to check and obtain root privileges.

```shell
adb devices				//Check whether the ADB device is detected
adb root				//Get root permission
```

(2) Transfer `boot.img` to the `/data` directory of the development board.

```shell
adb push logo.img /data
```

(3) Obtain privileges through the board's debug serial port, then enter the `/data` directory and write `boot.img` to the logo partition.

```shell
su													//Get serial-port permissions
dd if=logo.img of=/dev/block/by-name/logo			//Write logo.img to the logo partition
```

Reboot for verification.

### Replacing During update.img Build

No `logo.img` is generated during the image build, so place the packaged `logo.img` in the `kernel-5.10` directory of the source code, modify the packaging script `mkimage.sh` in the source directory, and add a line of commands for the `logo.img` partition. At the end, the script copies the images in the path and packages them.

> `mkimage.sh`

```shell
copy_images $KERNEL_PATH/resource.img $IMAGE_PATH/resource.img
copy_images_from_out boot.img
copy_images_from_out boot-debug.img
copy_images_from_out vendor_boot.img
copy_images_from_out vendor_boot-debug.img
copy_images_from_out recovery.img
copy_images_from_out super.img
copy_images $OUT/userdata.img $IMAGE_PATH/data.img
copy_images kernel-5.10/logo.img $IMAGE_PATH/logo.img
```

After confirming the script is modified correctly and the required `logo.img` is stored in the `kernel-5.10` directory of the source path, you can run the build and packaging command. Finally, flash the packaged `update.img` to the development board for verification.
