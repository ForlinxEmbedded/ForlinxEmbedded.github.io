# OK3588 5.10.209 Buildroot Changing TypeC0 and TypeC1 to Type-A Host

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 06/03/2025 | V1.0 | Initial release |

## Overview

This method must be tested by wiring on a Forlinx carrier board.

Patch file involved:

[TypeC-to-TypeAhost.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2025/patch/45444988/1741248742303-cd3ad9db-473a-43fa-8f03-a60a49bfcec0.patch)

## Background

Many customers do not need the Type-C interface of the Forlinx carrier board when designing their own carrier board; instead, they need a Type-A interface. This method changes the full-function Type-C ports on the development board to Type-A Host functionality.

## Description

This method applies to both OK3588 and OK3576. It consists of three modifications: (1) remove the device tree description of the FUSB302 CC chip and the DisplayPort display section; (2) specify the controller as host mode; (3) specify the power supply interface.

## 1. Software Modification: Device Tree

The device tree below changes both Type-C ports on the OK3588 development board to host functionality. If you only want to modify one Type-C port, pay attention to the annotations on the right and modify only the corresponding node.

```diff
diff --git a/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi b/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
index 6dc06d53e..46eaf4f4a 100644
--- a/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
+++ b/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
@@ -719,72 +719,6 @@
         status = "okay";
     };

-	usbc0: fusb302@22 {        														# typec0
-		compatible = "fcs,fusb302";
-		reg = <0x22>;
-		interrupt-parent = <&gpio1>;
-		interrupts = <RK_PB0 IRQ_TYPE_LEVEL_LOW>;
-		pinctrl-names = "default";
-		pinctrl-0 = <&usbc0_int>;
-		vbus-supply = <&vbus5v0_typec0>;
-		status = "okay";
-
-		ports {
-			#address-cells = <1>;
-			#size-cells = <0>;
-
-			port@0 {
-				reg = <0>;
-				usbc0_role_sw: endpoint@0 {
-					remote-endpoint = <&dwc3_0_role_switch>;
-				};
-			};
-		};
-
-		usb_con0: connector {
-			compatible = "usb-c-connector";
-			label = "USB-C";
-			data-role = "dual";
-			power-role = "dual";
-			try-power-role = "sink";
-			op-sink-microwatt = <1000000>;
-			sink-pdos =
-				<PDO_FIXED(5000, 1000, PDO_FIXED_USB_COMM)>;
-			source-pdos =
-				<PDO_FIXED(5000, 3000, PDO_FIXED_USB_COMM)>;
-
-			altmodes {
-				#address-cells = <1>;
-				#size-cells = <0>;
-
-				altmode@0 {
-					reg = <0>;
-					svid = <0xff01>;
-					vdo = <0xffffffff>;
-				};
-			};
-
-			ports {
-				#address-cells = <1>;
-				#size-cells = <0>;
-
-				port@0 {
-					reg = <0>;
-					usbc0_orien_sw: endpoint {
-						remote-endpoint = <&usbdp_phy0_orientation_switch>;
-					};
-				};
-
-				port@1 {
-					reg = <1>;
-					dp0_altmode_mux: endpoint {
-						remote-endpoint = <&usbdp_phy0_dp_altmode_mux>;
-					};
-				};
-			};
-		};
-	};
-
 };

 &i2c3 {
@@ -846,71 +780,6 @@
 		status = "okay";
 	};

-	usbc1: fusb302@22 {																#typec1
-		compatible = "fcs,fusb302";
-		reg = <0x22>;
-		interrupt-parent = <&gpio1>;
-		interrupts = <RK_PB3 IRQ_TYPE_LEVEL_LOW>;
-		pinctrl-names = "default";
-		pinctrl-0 = <&usbc1_int>;
-		vbus-supply = <&vbus5v0_typec1>;
-		status = "okay";
-
-		ports {
-			#address-cells = <1>;
-			#size-cells = <0>;
-
-			port@0 {
-				reg = <0>;
-				usbc1_role_sw: endpoint@0 {
-					remote-endpoint = <&dwc3_1_role_switch>;
-				};
-			};
-		};
-
-		usb_con1: connector {
-			compatible = "usb-c-connector";
-			label = "USB-C";
-			data-role = "dual";
-			power-role = "dual";
-			try-power-role = "sink";
-			op-sink-microwatt = <1000000>;
-			sink-pdos =
-				<PDO_FIXED(5000, 1000, PDO_FIXED_USB_COMM)>;
-			source-pdos =
-				<PDO_FIXED(5000, 3000, PDO_FIXED_USB_COMM)>;
-
-			altmodes {
-				#address-cells = <1>;
-				#size-cells = <0>;
-
-				altmode@0 {
-					reg = <0>;
-					svid = <0xff01>;
-					vdo = <0xffffffff>;
-				};
-			};
-
-			ports {
-				#address-cells = <1>;
-				#size-cells = <0>;
-
-				port@0 {
-					reg = <0>;
-					usbc1_orien_sw: endpoint {
-						remote-endpoint = <&usbdp_phy1_orientation_switch>;
-					};
-				};
-
-				port@1 {
-					reg = <1>;
-					dp1_altmode_mux: endpoint {
-						remote-endpoint = <&usbdp_phy1_dp_altmode_mux>;
-					};
-				};
-			};
-		};
-	};
 };

 &i2c7 {
@@ -1256,11 +1125,12 @@
 };

 &u2phy0_otg {															
+	phy-supply = <&vbus5v0_typec0>;													#typec0
 	status = "okay";
 };

 &u2phy1_otg {
-	phy-supply = <&vcc5v0_sys>;														#typec1	
+	phy-supply = <&vbus5v0_typec1>;
 	status = "okay";
 };

@@ -1290,25 +1160,7 @@

 &usbdp_phy0 {																						#typec0
 	status = "okay";
-	orientation-switch;
	rockchip,dp-lane-mux = <2 3>;
-	svid = <0xff01>;
-	sbu1-dc-gpios = <&gpio4 RK_PA0 GPIO_ACTIVE_HIGH>;
-	sbu2-dc-gpios = <&gpio4 RK_PB0 GPIO_ACTIVE_HIGH>;
-
-	port {
-		#address-cells = <1>;
-		#size-cells = <0>;
-		usbdp_phy0_orientation_switch: endpoint@0 {
-			reg = <0>;
-			remote-endpoint = <&usbc0_orien_sw>;
-		};
-
-		usbdp_phy0_dp_altmode_mux: endpoint@1 {
-			reg = <1>;
-			remote-endpoint = <&dp0_altmode_mux>;
-		};
-	};
 };

 &usbdp_phy0_dp {
@@ -1324,40 +1176,14 @@
 };

 &usbdrd_dwc3_0 {																						#typec0
-	dr_mode = "otg";
-	usb-role-switch;
+	dr_mode = "host";
 	status = "okay";
-	port {
-		#address-cells = <1>;
-		#size-cells = <0>;
-		dwc3_0_role_switch: endpoint@0 {
-			reg = <0>;
-			remote-endpoint = <&usbc0_role_sw>;
-		};
-	};
 };

 &usbdp_phy1 {																								#typec1
 	status = "okay";
-	orientation-switch;
	rockchip,dp-lane-mux = <2 3>;
-	svid = <0xff01>;
-	sbu1-dc-gpios = <&gpio4 RK_PA1 GPIO_ACTIVE_HIGH>;
-	sbu2-dc-gpios = <&gpio4 RK_PA2 GPIO_ACTIVE_HIGH>;
-
-	port {
-		#address-cells = <1>;
-		#size-cells = <0>;
-		usbdp_phy1_orientation_switch: endpoint@0 {
-			reg = <0>;
-			remote-endpoint = <&usbc1_orien_sw>;
-		};
-
-		usbdp_phy1_dp_altmode_mux: endpoint@1 {
-			reg = <1>;
-			remote-endpoint = <&dp1_altmode_mux>;
-		};
-	};
 };

 &usbdp_phy1_dp {
@@ -1374,16 +1200,7 @@

 &usbdrd_dwc3_1 {																							#typec1
 	status = "okay";
-	dr_mode = "otg";
-	usb-role-switch;
-	port {
-		#address-cells = <1>;
-		#size-cells = <0>;
-		dwc3_1_role_switch: endpoint@0 {
-			reg = <0>;
-			remote-endpoint = <&usbc1_role_sw>;
-		};
-	};
+	dr_mode = "host";
 };

 &usbhost3_0 {

```

Apply the patch above to the device tree file, using the OK3588 Linux 5.10.209 device tree file `kernel/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi` as an example.

## Power Supply Node Description

Note that because there is no FUSB302 to determine whether power is supplied, in host mode the host device must actively supply power to the slave device. Therefore, the `phy-supply` field under the corresponding PHY node must be filled in manually. It corresponds to the `vbus-supply` node of the FUSB302 node.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-typec-to-type-a-host-en/1770780734834_08346013_e507_4290_8522_53cc503b98a7.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-typec-to-type-a-host-en/1770780788329_81428b8e_ed04_44cc_83d8_7233e2d71a67.png)
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-typec-to-type-a-host-en/1770780816777_26242108_307e_4fd1_9c18_d09192a4a471.png)

Apply the patch file to the kernel:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-typec-to-type-a-host-en/1741248800750_b2a35198_a441_4baf_88da_5c46ac954ab3.png)

Compile the kernel and flash the boot.img image to verify functionality.

## 2. Hardware Changes

To test Type-A Host functionality on the Forlinx carrier board, an external Type-A socket is required, connected as follows:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-typec-to-type-a-host-en/1741248830282_78d5ab70_a0d3_4448_b706_28a079396fc1.png)

At TypeC0, connect the six wires in the red box above, plus the power and GND wires.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-typec-to-type-a-host-en/1741248840655_fa600cd7_3213_45c5_a050_abe1cb845d34.png)

The same applies to TypeC1.

PS: **Because USB 3.0 is a high-speed signal line with high signal-rate requirements, keep the jumper wires as short as possible.**

## 3. Function Verification

### 1. TypeC0

Update the boot image on the SoM. With the hardware changes in place, insert a USB flash drive at TypeC0.

Use the `fdisk -l` command to query the USB flash drive.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-typec-to-type-a-host-en/1741248931403_adfa9e6c_dab8_46eb_920d_f97365bc87cb.png)

You can see that the USB flash drive is detected.

Open `/run/media/sda1` to see that the USB flash drive is mounted successfully.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-typec-to-type-a-host-en/1741248946150_ac09e7f4_70f8_4494_a1f6_6737d4abe18a.png)

### 2. TypeC1

Use `fdisk -l` to query the USB flash drive.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-typec-to-type-a-host-en/1741248961965_ff8bde1e_38fb_4307_a199_b436f68f7d0e.png)

Open `/run/media/sdb1` to see that the USB flash drive is mounted successfully.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-typec-to-type-a-host-en/1741248974799_c788b765_f1c8_42f8_a425_a6165f23761c.png)
