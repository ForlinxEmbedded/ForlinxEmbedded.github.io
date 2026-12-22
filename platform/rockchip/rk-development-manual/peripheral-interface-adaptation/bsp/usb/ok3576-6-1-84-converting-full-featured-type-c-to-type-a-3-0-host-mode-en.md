# OK3576 6.1.84 Converting Full-featured Type-C to Type-A 3.0 Host Mode

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 26/05/2026 | V1.0 | Initial release |

## Overview

OK3576 Converting a Full-Featured Type-C Port to Type-A 3.0 Host Mode

# Background
Some customers change the full-featured Type-C interface to a Type-A interface with host functionality only when designing their own baseboard.

# I. Software Modification: Device Tree
There are essentially three parts to modify:

1. Remove the device tree description of the CC chip fusb302 and the DP display section.

2. Specify the controller as host mode.

3. Specify the power supply pin (typec0_pwren).

```diff
diff --git a/kernel-6.1/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi b/kernel-6.1/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
index 559f7816d5..e29f0d2c64 100644
--- a/kernel-6.1/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
+++ b/kernel-6.1/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi
@@ -638,71 +638,7 @@ ft5x06: ft5x06@38{
                status = "okay";
        };
 
-       usbc0: fusb302@22 {
-               compatible = "fcs,fusb302";
-               reg = <0x22>;
-               interrupt-parent = <&gpio0>;
-               interrupts = <RK_PA5 IRQ_TYPE_LEVEL_LOW>;
-               pinctrl-names = "default";
-               pinctrl-0 = <&usbc0_int>;
-               vbus-supply = <&vbus5v0_typec>;
-               status = "okay";
-               ports {
-                       #address-cells = <1>;
-                       #size-cells = <0>;
 
-                       port@0 {
-                               reg = <0>;
-                               usbc0_role_sw: endpoint {
-                                       remote-endpoint = <&usb_drd0_role_switch>;
-                               };
-                       };
-               };
-
-        usb_con: connector {
-            compatible = "usb-c-connector";
-            label = "USB-C";
-            data-role = "dual";
-            power-role = "dual";
-            try-power-role = "sink";
-            op-sink-microwatt = <1000000>;
-            sink-pdos =
-                                   <PDO_FIXED(5000, 1000, PDO_FIXED_USB_COMM)>;
-            source-pdos =
-                    <PDO_FIXED(5000, 3000, PDO_FIXED_USB_COMM)>;
-                       displayport = <&dp>;
-
-            altmodes {
-                #address-cells = <1>;
-                #size-cells = <0>;
-
-                altmode@0 {
-                                       reg = <0>;
-                                       svid = <0xff01>;
-                                       vdo = <0xffffffff>;
-                };
-            };
-
-            ports {
-                #address-cells = <1>;
-                #size-cells = <0>;
-
-                port@0 {
-                                       reg = <0>;
-                                       usbc0_orien_sw: endpoint {
-                                               remote-endpoint = <&usbdp_phy_orientation_switch>;
-                                       };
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
@@ -987,6 +923,7 @@ &u2phy1 {
 
 &u2phy0_otg {
        status = "okay";
+       phy-supply = <&vbus5v0_typec>;
        rockchip,typec-vbus-det;
 };
 
@@ -1026,25 +963,6 @@ &ufs {
 
 &usbdp_phy {
        status = "okay";
-       orientation-switch;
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
 };
 
 &usbdp_phy_dp {
@@ -1057,13 +975,7 @@ &usbdp_phy_u3 {
 
 &usb_drd0_dwc3 {
        status = "okay";
-       dr_mode = "otg";
-        usb-role-switch;
-        port {
-                usb_drd0_role_switch: endpoint {
-                        remote-endpoint = <&usbc0_role_sw>;
-                };
-        };
+       dr_mode = "host";
 };
 
 &usb_drd1_dwc3 {

```

Apply the above patch to the device tree file. Taking the 3576 Linux6.1.84 device tree file as an example: ok3576-linux-source/kernel/arch/arm64/boot/dts/rockchip/OK3576-C-common.dtsi

After modification, build the kernel and flash the boot.img image to verify the functionality.

# II. Verification
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/usb/ok3576-6-1-84-converting-full-featured-type-c-to-type-a-3-0-host-mode-en/1779853787840_f30e76a2_5a06_4dd1_ad35_e4846e3e8348.png)
