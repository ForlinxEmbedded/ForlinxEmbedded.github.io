# OK3506 6.1.99 Buildroot Changing the Debug Serial Port to UART2

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 30/05/2025 | V1.0 | Initial release |

## 1. Introduction

On the OK3506 carrier board, UART0 is used as the debug serial port. This document switches the debug serial port to UART2.

### 1.1 Hardware Environment

At the SoM connector, bring out pins 55 and 56 with jumper wires to expose the TX and RX pins for a USB-to-TTL adapter (note the GND connection on the adapter).

![SoM connector pins 55 and 56](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-changing-the-debug-serial-port-to-uart2-en/1748592258009_1471ed76_bfc6_4581_b9e1_81fbb06aa395.png)

## 2. Modification Method

Apply the patch below to `arch/arm/boot/dts/OK3506-S-common.dtsi` and `arch/arm/boot/dts/OK3506-S_linux_emmc.dts`. Then compile the kernel separately following the compilation manual and flash `boot.img` to verify.

### 2.1 Source Modification

```text
diff --git a/arch/arm/boot/dts/OK3506-S-common.dtsi b/arch/arm/boot/dts/OK3506-S-common.dtsi
index 6b55e696e..3c7a7a849 100644
--- a/arch/arm/boot/dts/OK3506-S-common.dtsi
+++ b/arch/arm/boot/dts/OK3506-S-common.dtsi
@@ -49,7 +49,9 @@ vcc5v0_otg0: vcc5v0-otg0-regulator {
 
 	fiq_debugger: fiq-debugger {
 		compatible = "rockchip,fiq-debugger";
-		rockchip,serial-id = <0>;
+		pinctrl-names = "default";
+		pinctrl-0 = <&rm_io0_uart2_rx &rm_io2_uart2_tx>;
+		rockchip,serial-id = <2>;
 		rockchip,wake-irq = <0>;
 		rockchip,irq-mode-enable = <1>;
 		rockchip,baudrate = <115200>;	/* Only 115200 and 1500000 */
@@ -334,7 +336,7 @@ &usb20_otg1 {
 &uart2 {
 	pinctrl-names = "default";
 	pinctrl-0 = <&rm_io0_uart2_rx &rm_io2_uart2_tx>;
-	status = "okay";
+	status = "disabled";
 };
 
 &can0 {
diff --git a/arch/arm/boot/dts/OK3506-S_linux_emmc.dts b/arch/arm/boot/dts/OK3506-S_linux_emmc.dts
index 6abf34fc4..cea897299 100644
--- a/arch/arm/boot/dts/OK3506-S_linux_emmc.dts
+++ b/arch/arm/boot/dts/OK3506-S_linux_emmc.dts
@@ -9,7 +9,7 @@
 
 / {
 	chosen {
-		bootargs = "earlycon=uart8250,mmio32,0xff0a0000 console=ttyFIQ0 root=PARTUUID=614e0000-0000 rw rootwait snd_aloop.index=7 snd_aloop.use_raw_jiffies=1";
+		bootargs = "console=ttyFIQ0 root=PARTUUID=614e0000-0000 rw rootwait snd_aloop.index=7 snd_aloop.use_raw_jiffies=1";
 	};
 };
```

## 3. Compile and Flash the Kernel Separately

```text
# Generate boot.img at kernel/boot.img
forlinx@ubuntu: ~/work/OK3506_Linux_Source$ ./build.sh kernel 
```

## 4. FAQ

If no log output appears after switching the debug serial port, test the UART2 loopback with the factory image to rule out a hardware issue.
