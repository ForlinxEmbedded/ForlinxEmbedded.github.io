# OK3506 Linux 6.1.99 Buildroot OTA Upgrade Support

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 10/09/2026 | V1.0 | Initial release |

## Scope

This document describes the OTA upgrade method for OK3506-S (eMMC) and applies to the OK3506 Linux 6.1.99 R4 materials. Other platforms can use it as a reference, but differences exist between platforms and must be adapted to the target system.

## Background

Many users require online OTA upgrades in real-world use.

## 1. Modification Method

Reference document: `docs/cn/Linux/Recovery/Rockchip_Developer_Guide_Linux_Upgrade_CN.pdf`

![Rockchip Linux upgrade guide](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-linux-6-1-99-buildroot-ota-upgrade-support-en/1789008317071_c406f80d_01bd_4110_a1c9_aad51fb1d619.png)

The required options are already selected by default in the recovery configuration of the OK3506 source tree; only the rootfs configuration file needs to be modified, as follows:

```text
diff --git a/buildroot/configs/rockchip_ok3506_emmc_defconfig b/buildroot/configs/rockchip_ok3506_emmc_defconfig
index 921fa77f5..d2e93cdf0 100644
--- a/buildroot/configs/rockchip_ok3506_emmc_defconfig
+++ b/buildroot/configs/rockchip_ok3506_emmc_defconfig
@@ -130,6 +130,9 @@ BR2_PACKAGE_QT5CHARTS=y
 BR2_PACKAGE_QT5SERIALPORT=y
 BR2_PACKAGE_QT5VIRTUALKEYBOARD=y
 BR2_PACKAGE_QUECTELCM=y
+BR2_PACKAGE_RECOVERY=y
+BR2_PACKAGE_RECOVERY_NO_UI=y
+BR2_PACKAGE_RECOVERY_USE_UPDATEENGINE=y
 BR2_PACKAGE_RIPGREP=y
 BR2_PACKAGE_RK3506=y
 BR2_PACKAGE_RKSCRIPT=y
```

Modify `buildroot/output/rockchip_ok3506_recovery/target/etc/init.d/S40recovery` and comment out the following content; otherwise the recovery boot hangs when upgrading from the command line.

![S40recovery modification](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-linux-6-1-99-buildroot-ota-upgrade-support-en/1789011085882_5a6b4a84_be76_46d4_b3a5_49984a6e22e9.png)

After the configuration change, run `./build.sh` for a full build to generate `update.img`, then update the image with the flashing tool.

## 2. OTA Upgrade

Upgrades support network download and local upgrade, and the partition to be upgraded can be specified. Run the following commands in the normal system.

Network upgrade:

```text
updateEngine --image_url=http://172.16.21.110:8080/recovery/update.img \
--misc=update --savepath=/userdata/update.img --reboot &
```

Local upgrade:

```text
updateEngine --image_url=/userdata/update.img --misc=update \
--savepath=/userdata/update.img --reboot &
```

⚠️ **Note:** Since the `update.img` image is placed in the userdata partition, the userdata partition is not updated during the upgrade. To upgrade userdata, place the image in external storage such as a USB drive or TF card, or in a memory path such as `tmp`.

**updateEngine parameters:**

```text
root@ok3506-buildroot:/# updateEngine --help
LOG_INFO: *** update_engine: V1.0.1-g<unknown> ***.
LOG_INFO: --misc=now             Linux A/B mode: Setting the current partition to bootable.
LOG_INFO: --misc=other           Linux A/B mode: Setting another partition to bootable.
LOG_INFO: --misc=update          Recovery mode: Setting the partition to be upgraded.
LOG_INFO: --misc=display         Display misc info.
LOG_INFO: --misc=wipe_userdata   Format data partition.
LOG_INFO: --misc_custom= < op >  Operation on misc for custom cmdlineLOG_INFO:         op:     read   Read custom cmdline to /tmp/custom_cmdlineLOG_INFO:                 write  Write /tmp/custom_cmdline to custom areaLOG_INFO:                 clean  clean custom areaLOG_INFO: --update               Upgrade mode.
LOG_INFO: --partition=0x3FFC00   Set the partition to be upgraded.(NOTICE: OTA not support upgrade loader and parameter)
LOG_INFO:                        0x3FFC00: 0011 1111 1111 1100 0000 0000.
LOG_INFO:                                  uboot trust boot recovery rootfs oem
LOG_INFO:                                  uboot_a uboot_b boot_a boot_b system_a system_b.
LOG_INFO:                        100000000000000000000000: Upgrade loader
LOG_INFO:                        010000000000000000000000: Upgrade parameter
LOG_INFO:                        001000000000000000000000: Upgrade uboot
LOG_INFO:                        000100000000000000000000: Upgrade trust
LOG_INFO:                        000010000000000000000000: Upgrade boot
LOG_INFO:                        000001000000000000000000: Upgrade recovery
LOG_INFO:                        000000100000000000000000: Upgrade rootfs
LOG_INFO:                        000000010000000000000000: Upgrade oem
LOG_INFO:                        000000001000000000000000: Upgrade uboot_a
LOG_INFO:                        000000000100000000000000: Upgrade uboot_b
LOG_INFO:                        000000000010000000000000: Upgrade boot_a
LOG_INFO:                        000000000001000000000000: Upgrade boot_b
LOG_INFO:                        000000000000100000000000: Upgrade system_a
LOG_INFO:                        000000000000010000000000: Upgrade system_b
LOG_INFO:                        000000000000001000000000: Upgrade misc
LOG_INFO:                        000000000000000100000000: Upgrade userdata
LOG_INFO: --reboot               Restart the machine at the end of the program.
LOG_INFO: --version_url=url      The path to the file of version.
LOG_INFO: --image_url=url        Path to upgrade firmware.
LOG_INFO: --savepath=url         save the update.img to url.
LOG_INFO: --version              the version of updateEngine
LOG_INFO: --rkdebug              Log output to serial port
LOG_INFO: --ui_rotation          UI rotation,has 4 angles(0-3).
```

## 3. Upgrading a Single Partition

To upgrade a single partition, for example userdata, follow these steps.

1. After modifying the userdata partition, run `./build.sh extra-parts` to build `userdata.img` separately.
2. Modify the `package-file` file to comment out the partitions that do not need to be changed, keeping only userdata:

```text
forlinx@ubuntu:~/work/3506/OK3506-linux-source$ ./build.sh edit-ota-package-file
# NAME  PATH
package-file    package-file
parameter       parameter.txt
bootloader      MiniLoaderAll.bin
#uboot  uboot.img
#misc   misc.img
#boot   boot.img
#recovery       recovery.img
#rootfs rootfs.img
#oem    oem.img
userdata        userdata.img
```

Note: it is recommended to keep `package-file`, `parameter`, and `bootloader`.

3. Build the upgrade image:

```text
forlinx@ubuntu:~/work/3506/OK3506-linux-source$ ./build.sh ota-updateimg
```

The resulting image is at `OK3506-linux-source/output/update-ota/Image/update.img`. This update image contains only the partitions that were not commented out, which reduces the space taken by partitions.

4. Upgrade the userdata partition alone. When upgrading userdata, `update.img` must not be placed under `/userdata`, and the userdata partition must be unmounted before the upgrade:

```text
umount /userdata
updateEngine --update --image_url=/tmp/update.img --misc=update --savepath=/tmp/update.img --partition=0x100 --reboot
```

`--partition=0x100` specifies that the userdata partition is to be updated. See the **updateEngine parameters** section above for the value corresponding to each partition.
