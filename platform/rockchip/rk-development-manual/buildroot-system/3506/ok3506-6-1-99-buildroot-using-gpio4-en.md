# OK3506 6.1.99 Buildroot Using GPIO4

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 25/06/2025 | V1.0 | Initial release |

## Overview

Based on OK3506J-S Linux 6.1.99 + Qt 5.15.11 User Materials R2, this document uses registers to test and use the GPIO4 group.

## Background

When LCD and MIPI display are not used, the GPIO4 group of IOs may be needed as outputs. If only GPIO4_B* pins are used, the display part does not need to be disabled in the device tree.

## Implementation

### 1. GPIO4 Description in the TRM

This is the description of GPIO4_A*. All MIPI-related parts must be disabled, then the IO registers of the GPIO4 group must be reconfigured.

![TRM description of GPIO4_A pins](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-using-gpio4-en/1750823276137_c996b736_4b8b_4947_9ca2_39d29522d106.png)

This is the description of GPIO4_B*. A register must be written first before general-purpose configuration.

![TRM description of GPIO4_B pins](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-using-gpio4-en/1750823502769_0f3953b6_cace_493a_90a9_f171e7393e76.png)

### 2. GPIO4_A* Configuration

⚠️ **Note:** These registers can only be configured in output mode; they cannot be used for interrupts or as inputs.

First disable all MIPI and display-related nodes in the device tree to release the MIPI function. For a complete shutdown, LCD and VOP are disabled as well; VOP and LCD may be kept depending on requirements.

```text
diff --git a/arch/arm/boot/dts/OK3506-S-common.dtsi b/arch/arm/boot/dts/OK3506-S-common.dtsi
index 6b55e696e..a88dd3d42 100644
--- a/arch/arm/boot/dts/OK3506-S-common.dtsi
+++ b/arch/arm/boot/dts/OK3506-S-common.dtsi
@@ -155,9 +155,9 @@ wireless_bluetooth: wireless-bluetooth {
 	vcc3v3_lcd: vcc3v3-lcd {
 		compatible = "regulator-fixed";
 		enable-active-high;
-		gpio = <&gpio0 RK_PA1 GPIO_ACTIVE_HIGH>;
+		//gpio = <&gpio0 RK_PA1 GPIO_ACTIVE_HIGH>;
 		pinctrl-names = "default";
-		pinctrl-0 = <&vcc3v3_lcd_en>;
+		//pinctrl-0 = <&vcc3v3_lcd_en>;
 		regulator-name = "vcc3v3_lcd";
 		regulator-min-microvolt = <3300000>;
 		regulator-max-microvolt = <3300000>;
@@ -348,45 +348,24 @@ &can1 {
 	pinctrl-0 = <&rm_io16_can1_rx &rm_io17_can1_tx>;
 	status = "okay";
 };
 
 
 &rga2 {
-	status = "okay";
+	status = "disabled";
 };
 
 &rng {
-	status = "okay";
+	status = "disabled";
 };
 
 &display_subsystem {
 	logo-memory-region = <&drm_logo>;
-	status = "okay";
+	status = "disabled";
 };
 
-&vop {
-	status = "okay";
-};
+/*&vop {
+	status = "disabled";
+};*/
 
 /* DSI */
-&dsi_dphy {
+/*&dsi_dphy {
 	status = "disabled";
-};
+};*/
 
-&vop_out_dsi {
+/*&vop_out_dsi {
 	status = "disabled";
 };
-
-&dsi_in_vop {
+*/
+/*&dsi_in_vop {
 	status = "disabled";
-};
+};*/
 
-&route_dsi {
+/*&route_dsi {
 	status = "disabled";
-};
+};*/
 
-&dsi {
+/*&dsi {
 	status = "disabled";
 	rockchip,lane-rate = <460>;
 	dsi_panel: panel@0 {
@@ -561,7 +540,7 @@ dsi_out_panel: endpoint {
 		};
 	};
 
-};
+};*/
 
 /* RGB */
 &rgb {
@@ -583,17 +562,17 @@ rgb_out_panel: endpoint@0 {
 	};
 };
 
-&vop_out_rgb {
+/*&vop_out_rgb {
 	status = "disabled";
 };
 
 &rgb_in_vop {
 	status = "disabled";
-};
+};*/
 
-&route_rgb {
+/*&route_rgb {
 	status = "disabled";
-};
+};*/
 
 &pinctrl {
 	leds_gpio {
@@ -602,11 +581,11 @@ work_led_gpio: work-led-gpio {
         };
     };
 
-	panel {
+	/*panel {
 		vcc3v3_lcd_en: vcc3v3-lcd-en {
 			rockchip,pins = <0 RK_PA1 RK_FUNC_GPIO &pcfg_pull_none>;
 		};
-	};
+	};*/
 
 	usb {
 		vcc5v0_otg0_en: vcc5v0-otg0-en {
 
diff --git a/arch/arm/boot/dts/rk3506.dtsi b/arch/arm/boot/dts/rk3506.dtsi
index 3f7562e65..e07f04f05 100644
--- a/arch/arm/boot/dts/rk3506.dtsi
+++ b/arch/arm/boot/dts/rk3506.dtsi
@@ -15,10 +15,10 @@ aliases {
 
 	display_subsystem: display-subsystem {
 		compatible = "rockchip,display-subsystem";
-		ports = <&vop_out>;
+		//ports = <&vop_out>;
 		status = "disabled";
 
-		route {
+		/*route {
 			route_dsi: route-dsi {
 				status = "disabled";
 				logo,uboot = "logo.bmp";
@@ -36,7 +36,7 @@ route_rgb: route-rgb {
 				charge_logo,mode = "center";
 				connect = <&vop_out_rgb>;
 			};
-		};
+		};*/
 	};
 
 	can0: can@ff320000 {
@@ -167,7 +167,7 @@ queue0 {
 		};
 	};
 
-	vop: vop@ff600000 {
+	/*vop: vop@ff600000 {
 		compatible = "rockchip,rk3506-vop";
 		reg = <0xff600000 0x200>, <0xff600a00 0x400>;
 		reg-names = "regs", "gamma_lut";
@@ -191,9 +191,9 @@ vop_out_dsi: endpoint@1 {
 				remote-endpoint = <&dsi_in_vop>;
 			};
 		};
-	};
+	};*/
 
-	dsi: dsi@ff640000 {
+	/*dsi: dsi@ff640000 {
 		compatible = "rockchip,rk3506-mipi-dsi";
 		reg = <0xff640000 0x10000>;
 		interrupts = <GIC_SPI 60 IRQ_TYPE_LEVEL_HIGH>;
@@ -238,7 +238,7 @@ dsi_dphy: phy@ff670000 {
 		reset-names = "apb";
 		#phy-cells = <0>;
 		status = "disabled";
-	};
+	};*/
 
 	dsmc_lb_slave: dsmc-lb-slave@ff880000 {
 		compatible = "rockchip,rk3506-dsmc-lb-slave";
@@ -493,7 +493,7 @@ port@0 {
 
 				rgb_in_vop: endpoint@0 {
 					reg = <0>;
-					remote-endpoint = <&vop_out_rgb>;
+					//remote-endpoint = <&vop_out_rgb>;
 				};
 			};
 		};
```

After MIPI is disabled, configure the registers to set the IO output levels.

⚠️ **Note:** All registers must be written or the configuration will not take effect. The specific definitions can be found in the TRM.

```text
root@ok3506-buildroot:/# io -4 0xff9a0804 0x00200000
root@ok3506-buildroot:/# io -4 0xff9a0854 0x30000000
root@ok3506-buildroot:/# io -4 0xff9a0a54 0x30000000
root@ok3506-buildroot:/# io -4 0xff288018 0x03000300
root@ok3506-buildroot:/# io -4 0xff6400a0 0x4
root@ok3506-buildroot:/# io -4 0xff67038c 0x4
root@ok3506-buildroot:/# io -4 0xff6703ac 0xfd   
root@ok3506-buildroot:/# io -4 0XFF1E0000 0x00020002    // A0, output high
root@ok3506-buildroot:/# io -4 0XFF1E0000 0x00020000    // IO output low

root@ok3506-buildroot:/# io -4 0XFF1E0000 0x00010001    // A1
root@ok3506-buildroot:/# io -4 0XFF1E0000 0x00010000

root@ok3506-buildroot:/# io -4 0xFF1E0000 0x00080008    // A2
root@ok3506-buildroot:/# io -4 0xFF1E0000 0x00080000
 
root@ok3506-buildroot:/# io -4 0xFF1E0000 0x00040000    // A3
root@ok3506-buildroot:/# io -4 0xFF1E0000 0x00040004

root@ok3506-buildroot:/# io -4 0xFF1E0000 0x00200020    // A4
root@ok3506-buildroot:/# io -4 0xFF1E0000 0x00200000

root@ok3506-buildroot:/# io -4 0xFF1E0000 0x00100010    // A5
root@ok3506-buildroot:/# io -4 0xFF1E0000 0x00100000
```

### 3. GPIO_B* Configuration

For group B, simply write the following register to unlock it before use:

```text
io -4 -w 0xFF4D8840 0x00F000F0 
```

It can then be used. A device tree example is provided below for reference:

```text
keys:keys {
    compatible = "gpio-keys";
    pinctrl-names = "default";
    pinctrl-0 =<&key_gpio>;
    user_key: user_key {
        label = "user_key";
        linux,code = <11>;
        gpios = <&gpio4 RK_PB2 GPIO_ACTIVE_LOW>;
    };
    user_sw: user_sw {
        label = "user_sw";
        linux,code = <12>;
        gpios = <&gpio4 RK_PB3 GPIO_ACTIVE_LOW>;
    };

};
```

Here the pins are multiplexed as keys. During testing, write the register configuration first to enable them as general-purpose GPIO.

![Register configuration for general-purpose GPIO](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-using-gpio4-en/1751274646534_6e56aa16_cd4d_4ee0_8ad2_f9790043d7f3.png)

To export and use them directly, configure them as IO in the device tree or leave them unconfigured:

```text
echo 138 > /sys/class/gpio/export     // GPIO4_B2
echo 139 > /sys/class/gpio/export      // GPIO4_B3
echo out > /sys/class/gpio/gpio138/direction
echo 1 > /sys/class/gpio/gpio138/value
```

Use registers to configure GPIO4_B* output and input. In register `0XFF1E0000`, each bit corresponds to one GPIO; the upper 16 bits configure whether the output is high. The configuration below sets GPIO4_B2 high.

```text
io -4 0xFF1E0000 0x4000400     // Output high
io -4 0xFF1E0000 0x4000000     // Output low
```

![Register output configuration](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-using-gpio4-en/1751275858101_5e53dacf_c3a2_4d2c_9d27_7cac86b6a9c7.png)

Use a register to read the level changes of GPIO4_B*, which can be used to detect inputs.

![GPIO_EXT_PORT register in the TRM](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-using-gpio4-en/1751276101965_ed30b21e_0ad3_4945_b9dd_bf934b60212b.png)

Read the `GPIO_EXT_PORT` register value:

```text
io -4 -r 0xFF1E0070
```

After setting B2 and B3 low:

```text
root@ok3506-buildroot:/# io -4 -r 0xFF1E0070      // B2, B3 high
ff1e0070:  00000f00
root@ok3506-buildroot:/sys/class/gpio/gpio138# io -4 -r 0xFF1E0070
ff1e0070:  00000300                               // B2, B3 low
```
