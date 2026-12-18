# OK3506-S AMP Supporting Winbond NAND

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 31/07/2026 | V1.0 | Initial release |

## Overview

This guide describes how to enable Winbond NAND support in the AMP system on the OK3506.

## Background

- The current OK3506 uses a Winbond NAND. Linux 6.1.99 R4 supports this NAND by default, but AMP does not, so the following manual changes are required.

## 1. Applying the Patches

[3506-amp-r1-to-r2-patch.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/45444988/1785924529706-cc53870b-5b77-4639-bb8a-b138340c0f37.zip)

Extract the archive. It contains two patch files: apply 0001 first and then 0002. Both patches are applied under `source` in the source code directory.

Check the patch files for problems before using them.

```powershell
forlinx@ubuntu:~/35xx-nas/3506-amp/OK3506_Linux_Source$ git apply --check 0001-OK3506_AMP_R1-to-R2.patch
```

If there is no problem, there is no output.

![No output when the patch check passes](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AMP_System/ok3506-s-amp-supporting-winbond-nand-en/1785924726121_1ef09380_9cd1_411a_9013_c2239e165ce0.png)

If there is a problem, an error message is displayed.

![Error message when the patch check fails](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AMP_System/ok3506-s-amp-supporting-winbond-nand-en/1785924757901_0b152bbe_3fdc_4716_9d12_9b913a03878d.png)

The error above occurs because patch 0001 was not applied. After applying patch 0001, patch 0002 will not report an error.

```powershell
forlinx@ubuntu:~/35xx-nas/3506-amp/OK3506_Linux_Source$ git apply 0001-OK3506_AMP_R1-to-R2.patch
0001-OK3506_AMP_R1-to-R2.patch:1806: new blank line at EOF.
+
warning: 1 line adds whitespace errors.
```

![Patch application result](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/AMP_System/ok3506-s-amp-supporting-winbond-nand-en/1785924822541_093d026c_b46d_4543_9af7_14679b029d2f.png)

```powershell
forlinx@ubuntu:~/35xx-nas/3506-amp/OK3506_Linux_Source$ git apply --check 0002-OK3506_AMP_ROOTFS.patch
```

## 2. Replacing uboot.img and MiniLoaderAll.bin

[u-boot.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2026/rar/45201767/1785462247993-b7f463ec-b6db-47a7-8d13-a6336a9654cb.rar)

```markdown
forlinx@ubuntu:~/35xx-nas/3506-amp/OK3506_Linux_Source$ cd u-boot/
forlinx@ubuntu:~/35xx-nas/3506-amp/OK3506_Linux_Source/u-boot$ mv uboot.img uboot.img.bak 
forlinx@ubuntu:~/35xx-nas/3506-amp/OK3506_Linux_Source/u-boot$ mv MiniLoaderAll.bin MiniLoaderAll.bin.bak
forlinx@ubuntu:~/35xx-nas/3506-amp/OK3506_Linux_Source/u-boot$ cp /mnt/hgfs/share/3506-amp/uboot.img ./
forlinx@ubuntu:~/35xx-nas/3506-amp/OK3506_Linux_Source/u-boot$ cp /mnt/hgfs/share/3506-amp/MiniLoaderAll.bin ./
```

## 3. Copying rk3506_usbplug_v1.04.bin

[rkbin.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2026/rar/45201767/1785462401449-6b1fdf61-b200-4b61-922f-4a842f5dab01.rar)

```markdown
forlinx@ubuntu:~/35xx-nas/3506-amp/OK3506_Linux_Source$ cd rkbin/bin/rk35/
forlinx@ubuntu:~/35xx-nas/3506-amp/OK3506_Linux_Source/rkbin/bin/rk35$ cp /mnt/hgfs/share/3506-amp/rk3506_usbplug_v1.03.bin ./
forlinx@ubuntu:~/35xx-nas/3506-amp/OK3506_Linux_Source/rkbin/bin/rk35$ cp /mnt/hgfs/share/3506-amp/rk3506_usbplug_v1.04.bin ./
```

## 4. Building the Source Code

> **Note:** Winbond and Macronix NAND devices use different file systems for the 256 MB and 512 MB configurations, so you must select the corresponding configuration file for compilation.

- **256 MB:** Select `OK3506-S_linux_nand_rtt_defconfig`
- **512 MB:** Select `OK3506-S_linux_nand_rtt_512M_defconfig`
- **For NAND from other manufacturers, whether 256 MB or 512 MB, simply select `OK3506-S_linux_nand_rtt_defconfig`.**

```powershell
forlinx@ubuntu:~/35xx-nas/3506-amp/OK3506_Linux_Source$ ./build.sh chip
Log colors: message notice warning error fatal

Log saved at /home/forlinx/35xx-nas/3506-amp/OK3506_Linux_Source/output/sessions/2026-08-05_18-21-16
Pick a chip:

1. ok3506
2. rk3506
Which would you like? [1]: 1
Switching to chip: ok3506
Pick a defconfig:

1. OK3506-S_linux_emmc_defconfig
2. OK3506-S_linux_emmc_rtt_defconfig
3. OK3506-S_linux_emmc_tb_defconfig
4. OK3506-S_linux_nand_512M_defconfig
5. OK3506-S_linux_nand_defconfig
6. OK3506-S_linux_nand_mcu_512M_defconfig
7. OK3506-S_linux_nand_rtt_512M_defconfig
8. OK3506-S_linux_nand_rtt_defconfig
9. OK3506-S_linux_nand_tb_defconfig
10. OK3506-S_linux_sdmmc_defconfig
Which would you like? [1]: 8
Switching to defconfig: /home/forlinx/35xx-nas/3506-amp/OK3506_Linux_Source/device/rockchip/.chip/OK3506-S_linux_nand_rtt_defconfig
#
# configuration written to /home/forlinx/35xx-nas/3506-amp/OK3506_Linux_Source/output/.config
#
Using last kernel version(6.1)
forlinx@ubuntu:~/35xx-nas/3506-amp/OK3506_Linux_Source$ 
```

After the configuration is complete, perform a full build and flash using the generated `update.img`.
