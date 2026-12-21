# OK3576 6.1.84 Buildroot Converting a Full-Featured Type-C Port to Type-C/Type-A 2.0 Device Mode

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 11/06/2025 | V1.0 | Initial release |

## Overview
This method must be tested by flying wires on the Forlinx carrier board.

Patch file involved:

[3576-typec0-typeCA_usb2.0_device_only.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2025/patch/45535139/1749628499735-f8b80753-fd9a-46e0-8d84-c141293a559c.patch)

## Background
A customer changed the full-featured Type-C interface on a self-designed carrier board to a Type-C interface with USB 2.0 device function only. This method applies to both Type-C and Type-A interfaces.

## 1. Software Changes: Device Tree
```text
diff --git a/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi b/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
index 27ae7a877..4d4753da8 100644
--- a/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
+++ b/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
@@ -342,8 +342,8 @@ vbus5v0_typec: vbus5v0-typec {
                 regulator-min-microvolt = <5000000>;
                 regulator-max-microvolt = <5000000>;
                 enable-active-high;
-                regulator-boot-on;
-                regulator-always-on;
+                // regulator-boot-on;
+                // regulator-always-on;
                 gpio = <&gpio0 RK_PD1 GPIO_ACTIVE_HIGH>;
                 vin-supply = <&vcc5v0_device>;
                 pinctrl-names = "default";
@@ -645,71 +645,6 @@ ft5x06: ft5x06@38{
 		status = "okay";
 	};

-	usbc0: fusb302@22 {
-		compatible = "fcs,fusb302";
-		reg = <0x22>;
-		interrupt-parent = <&gpio0>;
-		interrupts = <RK_PA5 IRQ_TYPE_LEVEL_LOW>;
-		pinctrl-names = "default";
-		pinctrl-0 = <&usbc0_int>;
-		vbus-supply = <&vbus5v0_typec>;
-		status = "okay";
-		ports {
-			#address-cells = <1>;
-			#size-cells = <0>;
-
-			port@0 {
-				reg = <0>;
-				usbc0_role_sw: endpoint {
-					remote-endpoint = <&usb_drd0_role_switch>;
-				};
-			};
-		};
-
-        usb_con: connector {
-            compatible = "usb-c-connector";
-            label = "USB-C";
-            data-role = "dual";
-            power-role = "dual";
-            try-power-role = "sink";
-            op-sink-microwatt = <1000000>;
-            sink-pdos =
-				    <PDO_FIXED(5000, 1000, PDO_FIXED_USB_COMM)>;
-            source-pdos =
-                    <PDO_FIXED(5000, 3000, PDO_FIXED_USB_COMM)>;
-			displayport = <&dp>;
-
-            altmodes {
-                #address-cells = <1>;
-                #size-cells = <0>;
-
-                altmode@0 {
-					reg = <0>;
-					svid = <0xff01>;
-					vdo = <0xffffffff>;
-                };
-            };
-
-            ports {
-                #address-cells = <1>;
-                #size-cells = <0>;
-
-                port@0 {
-					reg = <0>;
-					usbc0_orien_sw: endpoint {
-						remote-endpoint = <&usbdp_phy_orientation_switch>;
-					};
-                };
-
-                port@1 {
-                    reg = <1>;
-                    dp_altmode_mux: endpoint {
-                        remote-endpoint = <&usbdp_phy_dp_altmode_mux>;
-                    };
-                };
-            };
-        };
-    };
 };

 &i2c5 {
@@ -1002,8 +937,9 @@ &u2phy1 {
 };

 &u2phy0_otg {
+	rockchip,sel-pipe-phystatus;
+	rockchip,dis-u2-susphy;
 	status = "okay";
  rockchip,typec-vbus-det;
 };

 &u2phy1_otg {
@@ -1035,45 +971,24 @@ &ufs {
 };

 &usbdp_phy {
-	status = "okay";
-	orientation-switch;
-        svid = <0xff01>;
-        sbu1-dc-gpios = <&gpio2 RK_PA6 GPIO_ACTIVE_HIGH>;
-        sbu2-dc-gpios = <&gpio2 RK_PA7 GPIO_ACTIVE_HIGH>;
-
-        port {
-                #address-cells = <1>;
-                #size-cells = <0>;
-
-                usbdp_phy_orientation_switch: endpoint@0 {
-                        reg = <0>;
-                        remote-endpoint = <&usbc0_orien_sw>;
-                };
-
-                usbdp_phy_dp_altmode_mux: endpoint@1 {
-                        reg = <1>;
-                        remote-endpoint = <&dp_altmode_mux>;
-                };
-        };
+	status = "disabled";
 };

 &usbdp_phy_dp {
-	status = "okay";
+	status = "disabled";
 };

 &usbdp_phy_u3 {
-	status = "okay";
+	status = "disabled";
 };

 &usb_drd0_dwc3 {
+	dr_mode = "peripheral";
+	phys = <&u2phy0_otg>;
+	phy-names = "usb2-phy";
+	maximum-speed = "high-speed";
+	snps,dis_u2_susphy_quirk;
 	status = "okay";
-	dr_mode = "otg";
-        usb-role-switch;
-        port {
-                usb_drd0_role_switch: endpoint {
-                        remote-endpoint = <&usbc0_role_sw>;
-                };
-        };
 };

 &usb_drd1_dwc3 {
```

Apply the above patch to the device tree file. Take the 3576 Linux 6.1.84 device tree file as an example: `ok3576-linux-source/kernel/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi`.

Add the patch file to the `ok3576-linux-source/kernel` directory, apply the patch, then build the kernel and flash the `boot.img` image to verify the function.

## 2. Hardware Changes
To test the Type-A device function on the Forlinx carrier board, an external Type-A socket is required, connected as follows:

![Type-A socket wiring](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3576/ok3576-6-1-84-buildroot-converting-a-full-featured-type-c-port-to-type-c-type-a-2-0-device-mode-en/1749628554868_599c9183_18c5_4527_9822_ddbf19a0360a.png)

Connect the two wires in the red box in the figure above, plus GND, to the external Type-A socket.

## 3. Function Verification
Update `boot.img` on the SoM. With the hardware changes in place, connect the PC to the development board.

On the virtual machine, use the `lsusb` command to check whether the development board is detected.

![lsusb detection](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3576/ok3576-6-1-84-buildroot-converting-a-full-featured-type-c-port-to-type-c-type-a-2-0-device-mode-en/1749628688411_eb698114_247b_4811_834a_ba0f7d2c0f9f.png)

The development board is detected.

Run the `adb` command to log in to the development board.

![adb login](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3576/ok3576-6-1-84-buildroot-converting-a-full-featured-type-c-port-to-type-c-type-a-2-0-device-mode-en/1749628723016_1e602e92_7582_4cc1_8b93_545d2552456d.png)
