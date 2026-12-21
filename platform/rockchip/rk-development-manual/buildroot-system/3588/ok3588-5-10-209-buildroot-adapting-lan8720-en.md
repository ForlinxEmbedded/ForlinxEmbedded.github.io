# OK3588 5.10.209 Adapting the LAN8720

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 31/01/2026 | V1.0 | Initial release |

## Overview

This manual describes how to use the LAN8720 100M PHY on OK3588, documenting the modification records and points requiring attention.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 31/01/2026 | V1.0 | Initial release |

## Modification Method

```shell
diff --git a/kernel-6.1/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi b/kernel-6.1/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
index b1f199ec3..7a09989f4 100644
--- a/kernel-6.1/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
+++ b/kernel-6.1/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
@@ -336,7 +336,7 @@ edp1-panel {
 		backlight = <&backlight_edp1>;
 		width-mm = <254>;
 		height-mm = <169>;
-		enable-gpios = <&gpio3 RK_PC1 GPIO_ACTIVE_HIGH>;
+		//enable-gpios = <&gpio3 RK_PC1 GPIO_ACTIVE_HIGH>;
 		status = "okay";

 		port {
@@ -642,7 +642,7 @@ rgmii_phy0: phy@1 {
 &mdio1 {
 	rgmii_phy1: phy@1 {
 		compatible = "ethernet-phy-ieee802.3-c22";
-		reg = <0x2>;
+		reg = <0x0>;
 	};
 };

@@ -672,10 +672,10 @@ &gmac0_rgmii_clk

 &gmac1 {
 	/* Use rgmii-rxid mode to disable rx delay inside Soc */
-       phy-mode = "rgmii-rxid";
-       clock_in_out = "output";
+       phy-mode = "rmii";
+       clock_in_out = "input";

-       snps,reset-gpio = <&gpio1 RK_PB4 GPIO_ACTIVE_LOW>;
-       snps,reset-active-low;
+       // snps,reset-gpio = <&gpio3 RK_PC1 GPIO_ACTIVE_LOW>;
+       // snps,reset-active-low;
 	/* Reset time is 20ms, 100ms for rtl8211f */
 	snps,reset-delays-us = <0 20000 100000>;
@@ -684,10 +684,9 @@ &gmac1 {
 	pinctrl-0 = <&gmac1_miim
 		     &gmac1_tx_bus2
 		     &gmac1_rx_bus2
-		     &gmac1_rgmii_clk
-		     &gmac1_rgmii_bus>;
+		     &gmac1_clkinout>;

-	tx_delay = <0x44>;
+	// tx_delay = <0x44>;
 	/* rx_delay = <0x4f>; */

 	phy-handle = <&rgmii_phy1>;
diff --git a/kernel-6.1/arch/arm64/configs/OK3588-C-linux_defconfig b/kernel-6.1/arch/arm64/configs/OK3588-C-linux_defconfig
index 486d12589..735a06a76 100644
--- a/kernel-6.1/arch/arm64/configs/rockchip_defconfig
+++ b/kernel-6.1/arch/arm64/configs/rockchip_defconfig
@@ -718,3 +718,4 @@ CONFIG_RCU_CPU_STALL_TIMEOUT=60
 CONFIG_FUNCTION_TRACER=y
 CONFIG_BLK_DEV_IO_TRACE=y
 CONFIG_LKDTM=y
+CONFIG_SMSC_PHY=y
\ No newline at end of file
```

## Points Requiring Attention

### Clock Mode

The LAN8720 has two clock modes: REF_CLK In Mode and REF_CLK Out Mode. The clock mode of the PHY chip is determined by its nINTSEL pin, so you must confirm which clock mode the schematic is designed for in order to control this pin's level. Also note that the device tree must be modified so that the MAC clock mode matches.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-adapting-lan8720-en/1769847900967_f147261a_40c4_4efc_a271_a0bbd8956b20.png)

In CLKin mode, an external crystal provides a 50 MHz clock to both the MAC and the PHY.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-adapting-lan8720-en/1769847912641_cbc26585_7a88_4a09_99c6_0910fc6848fc.png)

In CLKout mode, the PHY uses a 25 MHz crystal, multiplies it to 50 MHz, and provides it to the MAC.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-adapting-lan8720-en/1769847921668_3a809cb8_8788_4977_b4e0_677b3ef4a33d.png)

### Reset

For the LAN8720 to work normally, the reset timing also requires attention. First, check the reset pin assignment. When debugging the LAN8720 on OK3588, the PHY chip could not be detected; measuring the reset showed a reset period of about 150 ms after the kernel started—a long and relatively late reset that occurs in the kernel phase. Since the hardware already implements a reset sequence, the reset logic is commented out in the device tree and the reset is handled by the hardware; after startup, the PHY chip is detected.
