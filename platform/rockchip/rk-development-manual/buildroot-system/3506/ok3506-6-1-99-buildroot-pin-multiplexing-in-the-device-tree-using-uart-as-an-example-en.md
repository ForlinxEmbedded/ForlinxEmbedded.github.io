# OK3506 6.1.99 Buildroot Pin Multiplexing in the Device Tree Using UART as an Example

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 31/10/2025 | V1.0 | Initial release |

⚠️ **Note:** This document mainly covers multiplexing UART3 and UART5_M1 on OK3506. Since the UART driver is already included in the system by default, only device tree multiplexing is described; other functions follow the same principle.

## 1. Objective

Implement multiplexing of UART3 and UART5_M1 on OK3506.

## 2. Modification Method

### 2.1 Steps for Multiplexing UART

1. Select the pins and check the pin multiplexing table to confirm they can be multiplexed as UART.
2. Identify the native functions of the pins and comment them out in the device tree to avoid multiplexing conflicts.
3. Locate the pinctrl pin descriptions.
4. Describe the function to be multiplexed and comment out the native function of the pin (the OK3506 common device tree path is `kernel/arch/arm/boot/dts/OK3506-S-common.dtsi`).

#### 2.1.1 Pin Selection

The pin multiplexing table shows the current function of each pin and the functions it can be multiplexed to. The current function follows the **Development Board Pin Function** column of the pin multiplexing table. In the "Atl7" column, some pins have a blue background; these pins can be clicked and selected from a drop-down list of 98 functions.

Here, connector pin 91 (GPIO0_C3) is multiplexed as `uart3_tx` and connector pin 92 (GPIO0_C4) as `uart3_rx`, as shown below.

![UART3 pin selection](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-pin-multiplexing-in-the-device-tree-using-uart-as-an-example-en/1761903257433_dc47fff5_d2e9_4196_b4dc_45ba64b47e99.png)

UART5 is special compared with other UARTs: the pin multiplexing table shows two pin groups that can be multiplexed as UART5 M0 and M1.

![UART5 M0 and M1 pin groups](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-pin-multiplexing-in-the-device-tree-using-uart-as-an-example-en/1761903269978_b9e2598e_b7fa_44f8_bd3a_e5c273a8d70d.png)

The `uart5_m1` group is selected here.

#### 2.1.2 Identify the Native Functions of the Pins

According to the pin multiplexing table, the native function of the UART3 pin group is `can0`, and that of the `uart5_m1` group is `lcdc`.

#### 2.1.3 Locate the pinctrl Pin Descriptions

Rockchip pin configuration files:

- `kernel/arch/arm/boot/dts/rk3506-pinctrl-rmio.dtsi`
- `kernel/arch/arm/boot/dts/rk3506-pinctrl.dtsi`

Most pin multiplexing can be referenced from `kernel/arch/arm/boot/dts/rk3506-pinctrl-rmio.dtsi`. For example, `0 RK_PC3` multiplexed as `uart3 tx` and `0 RK_PC4` as `uart3 rx` can be found there as shown below.

![UART3 pinctrl description part 1](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-pin-multiplexing-in-the-device-tree-using-uart-as-an-example-en/1761903986733_fbace342_de34_4e20_acbc_ebeb7a3ba0b4.png)

![UART3 pinctrl description part 2](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-pin-multiplexing-in-the-device-tree-using-uart-as-an-example-en/1761903995933_6e25b95a_00ee_4083_ad1f_d3e1bf775e8f.png)

UART5 can be found in `kernel/arch/arm/boot/dts/rk3506-pinctrl.dtsi`, as shown below.

![UART5 pinctrl description](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-pin-multiplexing-in-the-device-tree-using-uart-as-an-example-en/1761904059392_8cbc1613_499d_4c4e_bfed_168bb7ff2845.png)

#### 2.1.4 Describe the UART Functions in the Device Tree and Comment Out the Native Functions

```text
diff --git a/arch/arm/boot/dts/OK3506-S-common.dtsi b/arch/arm/boot/dts/OK3506-S-common.dtsi
index 4c6f947ee..644f986f2 100644
--- a/arch/arm/boot/dts/OK3506-S-common.dtsi
+++ b/arch/arm/boot/dts/OK3506-S-common.dtsi
@@ -16,8 +16,8 @@ / {
        compatible = "forlinx,ok3506", "rockchip,rk3506";
 
        forlinx-control {
-               status = "disabled";
-               disp_type = "mipi";     // mipi or rgb
+               status = "okay";
+               disp_type = "off";      // mipi or rgb
        };
 
        acodec_sound: acodec-sound {
@@ -341,11 +341,22 @@ &uart2 {
        pinctrl-0 = <&rm_io0_uart2_rx &rm_io2_uart2_tx>;
        status = "okay";
 };
+&uart3 {
+        pinctrl-names = "default";
+        pinctrl-0 = <&rm_io20_uart3_rx &rm_io19_uart3_tx>;
+        status = "okay";
+};
+&uart5 {
+        pinctrl-names = "default";
+        pinctrl-0 = <&uart5m1_xfer_pins>;
+        status = "okay";
+};
+
 
 &can0 {
        pinctrl-names = "default";
        pinctrl-0 = <&rm_io19_can0_tx &rm_io20_can0_rx>;
-       status = "okay";
+       status = "disabled";
 };
 
 &can1 {
```

### 2.2 Verification

Following the user manual and compilation manual, compile the kernel separately and flash `boot.img`, or run a full build and flash the complete `update.img`. On the board, `ls /dev` shows that the driver has registered the `ttyS3` and `ttyS5` nodes successfully.

![ttyS3 and ttyS5 device nodes](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-pin-multiplexing-in-the-device-tree-using-uart-as-an-example-en/1761904238350_d1197ac7_e84d_4510_88d7_7657a6717ae2.png)
