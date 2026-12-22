# OK3588 Converting Full-featured Type-C0 to Type-C/Type-A 2.0 Device Mode

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 21/05/2026 | V1.0 | Initial release |

# Background
Some customers change the full-featured Type-C interface to a Type-C interface with USB 2.0 device functionality only when designing their own baseboard. This method applies to both Type-C and Type-A interfaces.

Note that this method applies only when the Type-C interface uses just the two USB 2.0 signal lines.


# I. Software Modification: Device Tree
```diff
diff --git a/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi b/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
index ca57b7d2d..d5c1b6b92 100644
--- a/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
+++ b/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
@@ -715,72 +715,6 @@ gt9xx_dsi0: gt9xx@14 {
         status = "okay";
     };
 
-       usbc0: fusb302@22 {
-               compatible = "fcs,fusb302";
-               reg = <0x22>;
-               interrupt-parent = <&gpio1>;
-               interrupts = <RK_PB0 IRQ_TYPE_LEVEL_LOW>;
-               pinctrl-names = "default";
-               pinctrl-0 = <&usbc0_int>;
-               vbus-supply = <&vbus5v0_typec0>;
-               status = "okay";
-
-               ports {
-                       #address-cells = <1>;
-                       #size-cells = <0>;
-
-                       port@0 {
-                               reg = <0>;
-                               usbc0_role_sw: endpoint@0 {
-                                       remote-endpoint = <&dwc3_0_role_switch>;
-                               };
-                       };
-               };
-
-               usb_con0: connector {
-                       compatible = "usb-c-connector";
-                       label = "USB-C";
-                       data-role = "dual";
-                       power-role = "dual";
-                       try-power-role = "sink";
-                       op-sink-microwatt = <1000000>;
-                       sink-pdos =
-                               <PDO_FIXED(5000, 1000, PDO_FIXED_USB_COMM)>;
-                       source-pdos =
-                               <PDO_FIXED(5000, 3000, PDO_FIXED_USB_COMM)>;
-
-                       altmodes {
-                               #address-cells = <1>;
-                               #size-cells = <0>;
-
-                               altmode@0 {
-                                       reg = <0>;
-                                       svid = <0xff01>;
-                                       vdo = <0xffffffff>;
-                               };
-                       };
-
-                       ports {
-                               #address-cells = <1>;
-                               #size-cells = <0>;
-
-                               port@0 {
-                                       reg = <0>;
-                                       usbc0_orien_sw: endpoint {
-                                               remote-endpoint = <&usbdp_phy0_orientation_switch>;
-                                       };
-                               };
-
-                               port@1 {
-                                       reg = <1>;
-                                       dp0_altmode_mux: endpoint {
-                                               remote-endpoint = <&usbdp_phy0_dp_altmode_mux>;
-                                       };
-                               };
-                       };
-               };
-       };
-
 };
 
 &i2c3 {
 
@@ -1252,6 +1186,8 @@ &u2phy3 {
 };
 
 &u2phy0_otg {
+    rockchip,sel-pipe-phystatus;
+       rockchip,dis-u2-susphy;
        status = "okay";
 };
 
@@ -1285,34 +1221,15 @@ &usb_host1_ohci {
 };
 
 &usbdp_phy0 {
-       status = "okay";
-       orientation-switch;
-       rockchip,dp-lane-mux = <2 3>;
-       svid = <0xff01>;
-       sbu1-dc-gpios = <&gpio4 RK_PA0 GPIO_ACTIVE_HIGH>;
-       sbu2-dc-gpios = <&gpio4 RK_PB0 GPIO_ACTIVE_HIGH>;
-
-       port {
-               #address-cells = <1>;
-               #size-cells = <0>;
-               usbdp_phy0_orientation_switch: endpoint@0 {
-                       reg = <0>;
-                       remote-endpoint = <&usbc0_orien_sw>;
-               };
-
-               usbdp_phy0_dp_altmode_mux: endpoint@1 {
-                       reg = <1>;
-                       remote-endpoint = <&dp0_altmode_mux>;
-               };
-       };
+       status = "disabled";
 };
 
 &usbdp_phy0_dp {
-       status = "okay";
+       status = "disabled";
 };
 
 &usbdp_phy0_u3 {
-       status = "okay";
+       status = "disabled";
 };
 
 &usbdrd3_0 {
@@ -1320,17 +1237,12 @@ &usbdrd3_0 {
 };
 
 &usbdrd_dwc3_0 {
-       dr_mode = "otg";
-       usb-role-switch;
+       dr_mode = "peripheral";
+    		phys = <&u2phy0_otg>;
+       phy-names = "usb2-phy";
+       maximum-speed = "high-speed";
+       snps,dis_u2_susphy_quirk;
        status = "okay";
-       port {
-               #address-cells = <1>;
-               #size-cells = <0>;
-               dwc3_0_role_switch: endpoint@0 {
-                       reg = <0>;
-                       remote-endpoint = <&usbc0_role_sw>;
-               };
-       };
 };
 
 &usbdp_phy1 {
```

This method is common to both OK3588 and OK3576.

There are essentially four parts to modify:

1. Remove the device tree description of the CC chip fusb302 and delete the **usbc0: fusb302** node.

2. Configure the 2.0 PHY node by adding the **u2phy0_otg** property, indicating that usbdp_phy (3.0 PHY) is not used for control.

3. Disable the 3.0 PHY node: disable **usbdp_phy** and its child nodes **usbdp_phy0_dp** and **usbdp_phy0_u3**.

4. Configure the controller: set the USB controller **usbdrd_dwc3_0** node of typec0 to device (peripheral) mode and limit it to 2.0 speed.


Apply the above patch to the device tree file, build the kernel, and flash the boot.img image to verify the functionality.


## Test Image
[3588-5.10.209-typec0-usb20-device-boot.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/45535139/1779342644637-3be2552c-0702-4ce7-bb32-0a29c2b5b110.zip)

Flashing this boot.img alone provides a quick verification.

# **II. Functional Verification**
After updating boot.img on the SoM and completing the hardware changes,

connect a PC to the board's typec0 interface and run the adb command to log into the development board.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/usb/ok3588-converting-full-featured-type-c0-to-type-c-type-a-2-0-device-mode-en/1779330266965_de40e14b_84f4_4b9e_8c71_5f84e1664c59.png)

You will find that the output matches the serial terminal display.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/usb/ok3588-converting-full-featured-type-c0-to-type-c-type-a-2-0-device-mode-en/1779330989020_cce77c33_760a_45ad_b35a_57d187113dda.png)
