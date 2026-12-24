# OK3576 6.1.84 Forlinx Desktop 24.04 A/B Partitioning

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/03/2026 | V1.0 | Initial release |


## Overview

Using A/B partitioning on OK3576 6.1.84 Forlinx Desktop 24.04.

## 1. Patch Modifications

```text
diff --git a/device/rockchip/.chips/ok3576/OK3576_C_ubuntu24_defconfig b/device/rockchip/.chips/ok3576/OK3576_C_ubuntu24_defconfig
index 009a507a8..eaf6eb9df 100644
--- a/device/rockchip/.chips/ok3576/OK3576_C_ubuntu24_defconfig
+++ b/device/rockchip/.chips/ok3576/OK3576_C_ubuntu24_defconfig
@@ -4,6 +4,8 @@ RK_ROOTFS_PREBUILT_TOOLS=y
 RK_UBOOT_SPL=y
 RK_KERNEL_CFG="OK3576-C-ubuntu_defconfig"
 RK_KERNEL_DTS_NAME="OK3576-C-linux"
+RK_PARAMETER="parameter-ab.txt"
 RK_USE_FIT_IMG=y
-RK_UBUNTU=y
+#RK_UBUNTU=y
+RK_AB_UPDATE=y
```text
A/B partitioning requires corresponding U-Boot support. If you need A/B partitioning, contact Forlinx sales to request the appropriate U-Boot.

## 2. Building

Clean all previously generated build files first; otherwise a direct build will not generate `update-ab`:

```text
forlinx@ubuntu:~/3576/OK3576_linux_source$ ./build.sh cleanall
```text
Then run `./build.sh` to generate the update image.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3576/ok3576-6-1-84-forlinx-desktop-24-04-a-b-partitioning-en/1786093205530_d3111b95_873d_4684_b089_61ad92fdc5e3.png)

## 3. Testing

Reading the device partition table shows the A/B image and system:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3576/ok3576-6-1-84-forlinx-desktop-24-04-a-b-partitioning-en/1773983635830_49bade52_219f_467e_8611_0caf5455fe4f.png)

The file system also needs symlinks for the image partitions; otherwise switching partitions will fail:

```text
mkdir -p /dev/block/by-name
cd /dev/block/by-name/
ln -s  ../../mmcblk0p5 backup
ln -s  ../../mmcblk0p3 boot_a
ln -s  ../../mmcblk0p4 boot_b
ln -s  ../../mmcblk0p2 misc
ln -s  ../../mmcblk0p8 oem
ln -s  ../../mmcblk0p6 system_a
ln -s  ../../mmcblk0p7 system_b
ln -s  ../../mmcblk0p1 uboot
ln -s  ../../mmcblk0p9 userdata
```text
Use `misc` to mark the current partition as bootable; this must be done after the system has booted successfully, to mark the boot as successful.

The `updateEngine` tool is located in `device/rockchip/common/tools/armhf/` in the SDK. Copy it to `/usr/bin/`:

```text
chmod +x /usr/bin/updateEngine
```text
Mark the current system as successfully booted:

```text
updateEngine --misc=now
```text
Boot the other partition:

```text
updateEngine --misc=other --reboot
```text
Workflow:

1. Write a command to offset 4K of `misc` to instruct the bootloader to boot the other partition.
2. Reboot.
3. `--reboot` is optional; if omitted, the machine does not reboot immediately and the setting takes effect on the next reboot.

**Note:** The `updateEngine` program is invoked automatically after an OTA upgrade; no manual setting is required in that case.
