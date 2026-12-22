# OK3588 5.10.209 Legacy DP Configuration Method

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

The development board has a DP port in the form of a USB interface. Some customers do not need this full-featured Type-C, but instead require a standard DP interface.

# 1. Modify the approach
Here, we take the OK3588 development board's Type-C 0 interface as an example.

The main steps are:

1. The full-featured Type-C uses the fusb302 chip to achieve master-slave switching, power supply/consumption switching, and DP recognition. Therefore, it is necessary to first delete the description of fusb302 in the device tree.
2. Modify the number of lanes for DP.
3. Add the HPD pin. For non-Type-C interface outputs, whether it is a DP interface or an output through other adapter chips, the configuration process is basically the same, and the HPD pin needs to be configured in all cases. When actually assigning IO pins, the dedicated DP_HPD pin can be used. In this case, it is configured according to IOMUX, and a regular GPIO can also be used for detection. Here, we use the HPD-dedicated pin dp0m1_pins.

# 2. Modification Method
```diff
diff --git a/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi b/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
index ca57b7d2d..2cded3ad6 100644
--- a/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
+++ b/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi
@@ -587,6 +587,11 @@ &uart9 {
        status = "okay";
 };
 
+&dp0 {
+       pinctrl-0 = <&dp0m1_pins>;
+       pinctrl-names = "default";
+       status = "okay";
+};
 &can1 {
        pinctrl-0 = <&can1m1_pins>;
        status = "okay";
@@ -715,71 +720,6 @@ gt9xx_dsi0: gt9xx@14 {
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
 
 };
  
@@ -1285,26 +1225,8 @@ &usb_host1_ohci {
 };
 
 &usbdp_phy0 {
+       rockchip,dp-lane-mux = <0 1 2 3>;
        status = "okay";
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
 };
 
 &usbdp_phy0_dp {
@@ -1323,14 +1245,6 @@ &usbdrd_dwc3_0 {
        dr_mode = "otg";
        usb-role-switch;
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
(END)

```
