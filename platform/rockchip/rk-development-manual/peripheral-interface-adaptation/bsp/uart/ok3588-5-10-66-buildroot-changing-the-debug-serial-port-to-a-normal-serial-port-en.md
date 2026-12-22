# OK3588 5.10.66 Buildroot Changing the Debug Serial Port to a Normal Serial Port

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 22/12/2026 | V1.0 | Initial release |

## Overview

This method was tested and verified on OK3588-Linux 5.10.66 R5; other OK3588 platforms can also be verified with this method.

## 1. Introduction

In project design, it is not uncommon to run out of serial ports. In this case, the debug serial port can be converted to a normal serial port for use in the project.

PS: Serial ports can also be expanded through other interfaces. Modifying the debug serial port will make later project debugging more difficult, so choose this method **carefully**.

## 2. Objective

Change debug UART2 to a normal serial port, with normal serial functionality.

## 3. Modification Method

```diff
diff --git a/arch/arm64/boot/dts/rockchip/OK3588-C-Linux.dts b/arch/arm64/boot/dts/rockchip/OK3588-C-Linux.dts
index 8ea120342..41b134748 100644
--- a/arch/arm64/boot/dts/rockchip/OK3588-C-Linux.dts
+++ b/arch/arm64/boot/dts/rockchip/OK3588-C-Linux.dts
@@ -5,7 +5,7 @@
        compatible = "forlinx,ok3588", "rockchip,rk3588";

        chosen: chosen {
-               bootargs = "earlycon=uart8250,mmio32,0xfeb50000 console=ttyFIQ0 irqchip.gicv3_pseudo_nmi=0 root=PARTUUID=614e0000-0000 rw rootwait";
+               bootargs = "console=null irqchip.gicv3_pseudo_nmi=0 root=PARTUUID=614e0000-0000 rw rootwait";
        };

        cspmu: cspmu@fd10c000 {
@@ -42,7 +42,7 @@
                interrupts = <GIC_SPI 423 IRQ_TYPE_LEVEL_LOW>;
                pinctrl-names = "default";
                pinctrl-0 = <&uart2m0_xfer>;
-               status = "okay";
+               status = "disabled";
        };

        firmware {
diff --git a/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi b/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
index 6dc06d53e..28dd443e9 100644
--- a/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
+++ b/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
@@ -574,6 +574,12 @@
        };
 };

+&uart2 {
+       pinctrl-names = "default";
+       pinctrl-0 = <&uart2m0_xfer>;
+       status = "okay";
+};
+
 &uart4 {
        pinctrl-names = "default";
        pinctrl-0 = <&uart4m0_xfer>;
~
```

## 4. Verification Method

1. Apply the above patch to the kernel source, compile, and flash to the development board; **the SoM heartbeat LED should be normal**.
2. Connect the debug port; the following is observed in the serial terminal:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-66-buildroot-debug-serial-to-normal-serial-en/1737164370317_9542ca05_e918_4443_9028_6ef68a9f1a06.png)

The log output stops after the kernel startup section, indicating the modification was successful.

3. Log in to the development board via ADB and use the `fltest_uarttest` script to test the normal serial functionality of UART2.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-66-buildroot-debug-serial-to-normal-serial-en/1737164560704_1ff232e0_3774_46a2_bf4e_fc14491652d6.png)

Run the script on the ADB side and send the information in the red box above. If UART2 works normally, the serial terminal will receive the information in the red box.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-66-buildroot-debug-serial-to-normal-serial-en/1737164639443_fbd2cef7_a566_465e_a121_02a6a40bd76c.png)

The received information is normal, so the UART2 normal serial functionality works and the modification is successful.
