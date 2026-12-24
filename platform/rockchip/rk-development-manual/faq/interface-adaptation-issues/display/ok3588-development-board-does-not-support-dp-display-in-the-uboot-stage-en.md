# OK3588 Development Board Does Not Support DP Display in the U-Boot Stage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 25/11/2026 | V1.0 | Initial release |


## Overview

The OK3588 development board with a Forlinx carrier board does not support DisplayPort (DP) display during the U-Boot stage.

## Vendor Description

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/faq/interface-adaptation-issues/display/ok3588-development-board-does-not-support-dp-display-in-the-uboot-stage-en/1795508856211_04650cc2_7f19_478a_94d2_f8a5e549d9e1.png)

Forlinx OK3588 carrier boards use DP display over the Type-C interface, so a DP boot logo cannot be displayed.

## Proposed Solution (To Be Tested)

DP display over a Type-C port requires a CC controller chip, and the CC driver in U-Boot is not complete. To display a boot logo over DP, use a DP interface that is not routed through Type-C. For details, refer to the USB manual in the RK documentation.

The patch below is based on OK3588 Linux 6.1.118. Both DP interfaces are allocated 4 lanes, so the corresponding USB interfaces are changed to non-Type-C USB 2.0 host mode. For the 2-lane configuration, refer to [this guide](https://forlinx-book.yuque.com/rh74yu/rkword/yyp157w052uy1hnh). Neither solution has been verified on hardware; they are provided for reference only.

```text
diff --git a/kernel-6.1/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi b/kernel-6.1/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
index 0b1f41d6ba..f26f129db7 100644
--- a/kernel-6.1/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
+++ b/kernel-6.1/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
@@ -740,72 +740,6 @@ gt9xx_dsi0: gt9xx@14 {
         	status = "okay";
     	};
 
-	usbc0: fusb302@22 {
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
@@ -865,72 +799,7 @@ rx8010:rx8010@32 {
 		reg = <0x32>;
 		status = "okay";
 	};
-	usbc1: fusb302@22 {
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
@@ -1283,12 +1152,13 @@ &u2phy3 {
 
 // USB2.0 PHY0 OTG Port
 &u2phy0_otg {
+	phy-supply = <&vbus5v0_typec0>;
 	status = "okay";
 };
 
 // USB2.0 phy1 OTG Port
 &u2phy1_otg {
-	phy-supply = <&vcc5v0_sys>;
+	phy-supply = <&vbus5v0_typec0>;
 	status = "okay";
 };
 
@@ -1325,25 +1195,8 @@ &usb_host1_ohci {
 // USB3.0/DP Combo PHY1
 &usbdp_phy0 {
 	status = "okay";
-	orientation-switch;
-	rockchip,dp-lane-mux = <2 3>;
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
+	maximum-speed = "high-speed";
+	rockchip,dp-lane-mux = < 0 1 2 3>;
 };
 
 &usbdp_phy0_dp {
@@ -1360,40 +1213,17 @@ &usbdrd3_0 {
 };
 
 &usbdrd_dwc3_0 {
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
+	maximum-speed = "high-speed";
+	snps,dis_u2_susphy_quirk;
+	snps,usb2-lpm-disable;
 };
 
 &usbdp_phy1 {
 	status = "okay";
-	orientation-switch;
-	rockchip,dp-lane-mux = <2 3>;
-	svid = <0xff01>;
-	sbu1-dc-gpios = <&gpio4 RK_PA1 GPIO_ACTIVE_HIGH>;
-	sbu2-dc-gpios = <&gpio4 RK_PB2 GPIO_ACTIVE_HIGH>;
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
+	maximum-speed = "high-speed";
+	rockchip,dp-lane-mux = < 0 1 2 3>;
 };
 
 &usbdp_phy1_dp {
@@ -1411,16 +1241,10 @@ &usbdrd3_1 {
 
 &usbdrd_dwc3_1 {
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
+	maximum-speed = "high-speed";
+	snps,dis_u2_susphy_quirk;
+	snps,usb2-lpm-disable;
 };
 
 //USB3.0 HOST2 xHCI Controller
```
