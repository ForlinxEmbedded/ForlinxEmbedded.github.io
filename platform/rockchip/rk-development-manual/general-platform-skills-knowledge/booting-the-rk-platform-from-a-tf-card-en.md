# Booting the RK Platform from a TF Card

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 07/02/2025 | V1.0 | Initial release |


## Overview

This document describes how to boot RK platforms from a TF card.

## 1. TF Card Boot

In the Rockchip boot order, eMMC takes priority over the SD card. In theory, creating a boot card with the SD card tool and disabling eMMC at boot (holding the MaskRom button) should boot the image from the SD card. However, a boot card created from the factory `update.img` cannot boot into the system.

The reason is that the `misc` partition in `update.img` enters recovery mode after the first flash and formats the `userdata` and `oem` partitions. Those two partitions do not exist on the SD card, so booting fails. The following modifications are required.

## 2. OK3568 (4.19 Kernel)

> **Note:** This method applies to 4.19 kernel systems. For 5.10 and later systems, refer to the OK3588 method in Section 3.

1. Edit `OK3568-linux-source/device/rockchip/ok3568/BoardConfig-ok3568.mk` and change:

```text
export RK_MISC=wipe_all-misc.img
```text
to:

```text
RK_MISC=blank-misc.img
```text
2. Perform a full build to generate `update.img`, and update the `misc` partition in `update.img`.

3. Use the SD card creation tool and select the boot card option. The tool is in the documentation package under `Tools -> SDDiskTool_v1.69.zip` (or `Linux -> Tools -> SDDiskTool_v1.69.zip`).

![SDDiskTool boot card selection](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/general-platform-skills-knowledge/booting-the-rk-platform-from-a-tf-card-en/1744165535889_744e59f6_915c_4b9f_8a7a_3acebb482814.png)

![SD card creation tool](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/general-platform-skills-knowledge/booting-the-rk-platform-from-a-tf-card-en/1719739976359_95cd5ef1_711f_4ba2_b5fb_a65591d6d356.png)

4. After creating the card, insert the TF card, hold the MaskRom button to disable eMMC, and boot from the SD card.

> **Important:** Booting from a TF card multiplexes pin `GPIO0_A5` to `SDMMC_PWEN` during system startup. The pin is pulled high and periodically pulled low once for a reset operation. Although you can remux the pin back to GPIO after boot by modifying register `0xfdc20004` (`io -4 0xfdc20004 0xffff1001` or `devmem 0xfdc20004 w 0xffff1001`), be aware of its effect during the boot process. If your product design requires TF card booting, pay attention to this pin or avoid using it.

## 3. OK3588

1. Edit `source/kernel/arch/arm64/boot/dts/rockchip/OK3588-C-Linux.dts`:

```text
diff --git a/arch/arm64/boot/dts/rockchip/OK3588-C-Linux.dts b/arch/arm64/boot/dts/rockchip/OK3588-C-Linux.dts
index 8ea12034..fd10152c 100644
--- a/arch/arm64/boot/dts/rockchip/OK3588-C-Linux.dts
+++ b/arch/arm64/boot/dts/rockchip/OK3588-C-Linux.dts
@@ -5,7 +5,7 @@ / {
        compatible = "forlinx,ok3588", "rockchip,rk3588";

        chosen: chosen {
-               bootargs = "earlycon=uart8250,mmio32,0xfeb50000 console=ttyFIQ0 irqchip.gicv3_pseudo_nmi=0 root=PARTUUID=614e0000-0000 rw rootwait";
+               bootargs = "earlycon=uart8250,mmio32,0xfeb50000 console=ttyFIQ0 irqchip.gicv3_pseudo_nmi=0 root=/dev/mmcblk1p6 rw rootwait";
        };

        cspmu: cspmu@fd10c000 {
```text
2. Perform a full build to generate `update.img`.
3. Use the SD card tool to create a boot card with the image built from the modified device tree.
4. The OK3588 SoM contains an image. Without the boot card inserted, the system boots the image on the SoM; with the boot card inserted, it boots the image on the boot card. **No carrier board button needs to be pressed when using the boot card image.**

## Appendix: Description of the misc Partition in the Rockchip Official Documentation

From `docs/Linux/Recovery/Rockchip_Developer_Guide_Linux_Recovery_CN.pdf`:

![Rockchip documentation description of the misc partition](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/general-platform-skills-knowledge/booting-the-rk-platform-from-a-tf-card-en/1727684515503_7ef4823f_7e20_4a68_be26_17c85b5bd10a.png)
