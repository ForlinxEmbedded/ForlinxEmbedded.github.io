# OK3506 6.1.99 Buildroot Multiplexing SPI

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 30/08/2025 | V1.0 | Initial release |

## Overview

This document multiplexes the native debug serial pins 12 and 13 (native UART0) and pins 89 and 91 (native CAN0 and CAN1) to SPI0 in the kernel stage, and multiplexes pins 85 and 86 (native UART2) as the debug serial port.

⚠️ **Note:** Only kernel-stage modifications are involved, so debug serial output from before the kernel starts is not visible.

## Background

For SPI multiplexing configuration on OK3506, refer to this document.

## 1. Vendor Pin Configuration

Rockchip pin configuration files:

- `kernel/arch/arm/boot/dts/rk3506-pinctrl-rmio.dtsi`
- `kernel/arch/arm/boot/dts/rk3506-pinctrl.dtsi`

## 2. Code Modification

Multiplex the native debug serial pins 12 and 13 (native UART0) to SPI0, and pins 85 and 86 (native UART2) as the debug serial port. The SPI clock uses pin 89 and chip select CS0 uses pin 91, so the default CAN0 and CAN1 functions must be disabled.

```text
diff --git a/arch/arm/boot/dts/OK3506-S-common.dtsi b/arch/arm/boot/dts/OK3506-S-common.dtsi
index 6b55e696e..39223e3f9 100644
--- a/arch/arm/boot/dts/OK3506-S-common.dtsi
+++ b/arch/arm/boot/dts/OK3506-S-common.dtsi
@@ -49,7 +49,9 @@ vcc5v0_otg0: vcc5v0-otg0-regulator {
 
        fiq_debugger: fiq-debugger {
                compatible = "rockchip,fiq-debugger";
-               rockchip,serial-id = <0>;
+               pinctrl-names = "default";
+               pinctrl-0 = <&rm_io0_uart2_rx &rm_io2_uart2_tx>;
+               rockchip,serial-id = <2>;
                rockchip,wake-irq = <0>;
                rockchip,irq-mode-enable = <1>;
                rockchip,baudrate = <115200>;   /* Only 115200 and 1500000 */
@@ -334,20 +336,10 @@ &usb20_otg1 {
 &uart2 {
        pinctrl-names = "default";
        pinctrl-0 = <&rm_io0_uart2_rx &rm_io2_uart2_tx>;
-       status = "okay";
+       status = "disabled";
 };
 
-&can0 {
-       pinctrl-names = "default";
-       pinctrl-0 = <&rm_io19_can0_tx &rm_io20_can0_rx>;
-       status = "okay";
-};
 
 
-&can1 {
-       pinctrl-names = "default";
-       pinctrl-0 = <&rm_io16_can1_rx &rm_io17_can1_tx>;
-       status = "okay";
-};
 
 &i2c0 {
        clock-frequency = <400000>;
@@ -695,3 +698,31 @@ rgb_pins: rgb-pins {
 &soc_crit {
        temperature = <125000>;
 };
+&spi0 {
+       pinctrl-names = "default";
+       pinctrl-0 = <&rm_io23_spi0_mosi &rm_io22_spi0_miso &rm_io19_spi0_clk &rm_io20_spi0_csn0>;
+       status = "okay";
+       spi@0 {
+               compatible = "rockchip,spidev";
+               reg = <0>;
+               spi-max-frequency = <50000000>;
+       };
+
+};
diff --git a/arch/arm/boot/dts/OK3506-S_linux_emmc.dts b/arch/arm/boot/dts/OK3506-S_linux_emmc.dts
index 6abf34fc4..f8350252d 100644
--- a/arch/arm/boot/dts/OK3506-S_linux_emmc.dts
+++ b/arch/arm/boot/dts/OK3506-S_linux_emmc.dts
@@ -9,7 +9,8 @@
 
 / {
        chosen {
-               bootargs = "earlycon=uart8250,mmio32,0xff0a0000 console=ttyFIQ0 root=PARTUUID=614e0000-0000 rw rootwait snd_aloop.index=7 snd_aloop.use_raw_jiffies=1";
+               //bootargs = "earlycon=uart8250,mmio32,0xff0a0000 console=ttyFIQ0 root=PARTUUID=614e0000-0000 rw rootwait snd_aloop.index=7 snd_aloop.use_raw_jiffies=1";
+                 bootargs = "console=ttyFIQ0 root=PARTUUID=614e0000-0000 rw rootwait snd_aloop.index=7 snd_aloop.use_raw_jiffies=1";
        };
 };
 
diff --git a/arch/arm/configs/OK3506-S_linux_defconfig b/arch/arm/configs/OK3506-S_linux_defconfig
index 53538d515..4f1349dc7 100644
--- a/arch/arm/configs/OK3506-S_linux_defconfig
+++ b/arch/arm/configs/OK3506-S_linux_defconfig
@@ -126,6 +126,7 @@ CONFIG_SCSI=y
 # CONFIG_SCSI_PROC_FS is not set
 CONFIG_BLK_DEV_SD=y
 # CONFIG_BLK_DEV_BSG is not set
+CONFIG_SCSI_SPI_ATTRS=y
 # CONFIG_SCSI_LOWLEVEL is not set
 CONFIG_NETDEVICES=y
 # CONFIG_NET_CORE is not set
@@ -236,8 +237,11 @@ CONFIG_I2C_CHARDEV=y
 CONFIG_I2C_GPIO=y
 CONFIG_I2C_RK3X=y
 CONFIG_SPI=y
+CONFIG_SPI_BITBANG=y
+CONFIG_SPI_ROCKCHIP=y
 CONFIG_SPI_ROCKCHIP_FLEXBUS_FSPI=y
 CONFIG_SPI_ROCKCHIP_SFC=y
+CONFIG_SPI_SPIDEV=y
 # CONFIG_PTP_1588_CLOCK_KVM is not set
 CONFIG_GPIO_SYSFS=y
 CONFIG_POWER_RESET=y
@@ -252,6 +256,7 @@ CONFIG_DEVFREQ_THERMAL=y
 CONFIG_ROCKCHIP_THERMAL=y
 CONFIG_WATCHDOG=y
 CONFIG_DW_WATCHDOG=y
+CONFIG_MFD_RK806_SPI=y
 CONFIG_MFD_RK808=y
 CONFIG_REGULATOR_FIXED_VOLTAGE=y
 CONFIG_REGULATOR_GPIO=y
```

## 3. Test Method and Results

Jumper wires are required for verification. For the hardware changes to the UART, see: [https://forlinx-book.yuque.com/rh74yu/rkword/smx8lyy4y1de6edp](https://forlinx-book.yuque.com/rh74yu/rkword/smx8lyy4y1de6edp)

Short the SPI MISO and MOSI lines:

![SPI MISO and MOSI shorted](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-multiplexing-spi-en/1756541075177_8377b438_bbde_40ba_b739_e4640fed5c15.png)

Attachment: [spi test tool.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2025/zip/45534390/1756542213070-1a527dd7-d7a0-416e-b829-d68b58b163df.zip)
