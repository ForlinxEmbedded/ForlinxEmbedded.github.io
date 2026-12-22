# OK1126B 6.1.141 Buildroot U-Boot Modifying the bootdelay Parameter

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 02/04/2026 | V1.0 | Initial release |

## Overview

This article mainly introduces the screen adaptation method for OK1126B, which is applicable to OK1126B Linux 6.1.141 R1. Other platforms can refer to it, but there will be differences between different platforms, and customers need to modify it themselves to suit their own use.

During startup of the OK1126B system, the U-Boot stage has a default 1-second delay to allow users to enter the U-Boot menu. To remove or extend this delay, modify the U-Boot source code as follows:

Edit u-boot/configs/OK1126B-S_defconfig and make the following changes:

```diff
diff --git a/u-boot/configs/OK1126B-S_defconfig b/u-boot/configs/OK1126B-S_defconfig
index 44da6737d..bada93f88 100644
--- a/u-boot/configs/OK1126B-S_defconfig
+++ b/u-boot/configs/OK1126B-S_defconfig
@@ -30,7 +30,7 @@ CONFIG_SPL_LOAD_FIT=y
 CONFIG_SPL_FIT_IMAGE_POST_PROCESS=y
 CONFIG_SPL_FIT_HW_CRYPTO=y
 # CONFIG_SPL_SYS_DCACHE_OFF is not set
-CONFIG_BOOTDELAY=1
+CONFIG_BOOTDELAY=5
 # CONFIG_CONSOLE_MUX is not set
 CONFIG_SYS_CONSOLE_INFO_QUIET=y
 # CONFIG_DISPLAY_CPUINFO is not set
```

Save after modification, rebuild to generate uboot.img, and update the image for the change to take effect.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/uboot/ok1126b-6-1-141-buildroot-uboot-modifying-the-bootdelay-parameter-en/1790220380939_f375a500_471f_45c3_ad7a_0426e2d5f2af.png)
