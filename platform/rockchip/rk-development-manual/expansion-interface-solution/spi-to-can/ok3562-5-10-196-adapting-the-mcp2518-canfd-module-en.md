# OK3562 5.10.196 Adapting the MCP2518 CANFD Module

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Disclaimer
The copyright of this manual is owned by Forlinx Embedded Technology Co., Ltd. Without the written permission of the Company, no entity or individual has the right to copy, distribute, or reproduce any part of this manual in any form. Violators will be held legally liable.

All services provided by Forlinx Embedded Co., Ltd. are intended to assist users in accelerating the development of their products. Any programs, documents, test results, solutions, support, and other materials and information provided during the service process are for reference only. Users have the right not to use them or to modify them for their own reference. The company does not provide any guarantees regarding completeness, reliability, etc. The company shall not be held liable for any special, incidental, or indirect losses incurred by users during their use for any reason.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 2025/10/17 | V1.0 | Initial release |

## Overview

Adaptation of the MCP2518 on the OK3562 5.10.196.

The OK3562 supports SPI-to-CANFD, and the kernel already includes the SPI-to-CANFD driver. The following describes the process of adapting the MCP2518 and the test method.

Note: The OK3562 exposes an SPI pin header (P8) that supports SPI-to-CANFD.

Note: This document can also be used as a reference for adapting the MCP2518 on the OK3588; it has been verified.

## 1. Driver Adaptation
1. The OK3562 kernel already includes the MCP2518 driver file; enable it in the configuration.
2. Open the graphical configuration interface in the kernel directory with `make menuconfig ARCH=arm64`.

 ![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/spi-to-can/ok3562-5-10-196-adapting-the-mcp2518-canfd-module-en/d18_img001.png)

CAN_MCP251XFD in the figure above is the driver for the MCP2518 module.

 ![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/spi-to-can/ok3562-5-10-196-adapting-the-mcp2518-canfd-module-en/d18_img002.png)

1. Press `/` and search for `/mcp251` to locate the MCP2518 driver.
2. Select `2` to set it to `*` (built into the kernel).
3. Select `save` to save the configuration to the defconfig file: `/home/forlinx/3562/OK3562-linux-source/kernel/arch/arm64/configs/OK3562_Linux_defconfig`.

‍

## 2. Device Tree Adaptation
1. The OK3562 exposes one set of SPI pins:
2. After configuring the driver, modify the device tree file `OK3562-C-common.dtsi`.
3. The configuration details are as follows:

```diff
diff --git a/arch/arm64/boot/dts/rockchip/OK3562-C-common.dtsi b/arch/arm64/boot/dts/rockchip/OK3562-C-common.dtsi
index 158f03d70..671a491bf 100644
--- a/arch/arm64/boot/dts/rockchip/OK3562-C-common.dtsi
+++ b/arch/arm64/boot/dts/rockchip/OK3562-C-common.dtsi
@@ -19,6 +19,12 @@
        model = "Forlinx OK3562 Board";
        compatible = "forlinx,ok3562", "rockchip,rk3562";

+       mcp2518_clk: mcp2518-clk {
+            compatible = "fixed-clock";
+            #clock-cells = <0>;
+            clock-frequency = <40000000>;
+        };
+
        forlinx-control {
                status = "disabled";
                disp_type = "mipi";     //mipi or lvds
@@ -662,6 +668,13 @@
 };

 &pinctrl {
+
+       mcp2518 {
+               mcp2518_irq_pins:mcp2518_irq_pins {
+                       rockchip,pins = <4 RK_PB0 RK_FUNC_GPIO &pcfg_pull_none>;
+               };
+       };
+
        touch {
                gt928_lvds_gpio:gt928-lvds-gpio {
                        rockchip,pins = <3 RK_PB0 RK_FUNC_GPIO &pcfg_pull_none>,
@@ -980,13 +993,24 @@


 &spi2 {
+       pinctrl-names = "default";
+       pinctrl-0 = <&spi2m0_csn0 &spi2m0_csn1 &spi2m0_pins>;
        status = "okay";
-       spi_dev0: spi@0 {
+/*     spi_dev0: spi@0 {
                compatible = "rohm,dh2228fv";
                pl022,com-mode = <1>;
                spi-max-frequency = <10000000>;
                reg = <0>;
                status = "okay";
+       };*/
+       spi@0{
+               compatible = "microchip,mcp2518fd";
+               reg = <0>;
+               clocks = <&mcp2518_clk>;
+               pinctrl-names = "default";
+               pinctrl-0 = <&mcp2518_irq_pins>;
+               spi-max-frequency = <20000000>;
+               interrupts-extended= <&gpio4 RK_PB0 IRQ_TYPE_LEVEL_LOW>;
        };
 };
```


1. `mcp2518_clk` is the clock frequency node and must match the actual crystal frequency of the module.
2. The `INT` pin on the module is the interrupt pin; connect it to a controllable GPIO during adaptation.
3. Add the MCP2518 device tree information under the `spi2` node; the `compatible` value must be correct, as it is the key property for matching the driver.

## 3. Build and Flash
After configuring the driver and device tree above, build the kernel, flash it to the development board, and start testing.

1. Build the kernel separately in the source root directory.

```bash
forlinx@ubuntu:~/3562/OK3562-linux-source$ ./build.sh kernel
```

The image file `boot.img` is generated in the `kernel` directory under the source root.

2. Flash the image to the development board using `RKDevTool`, which can be found in the OK3562 User Data package.
1. Open the flashing tool.
2. Connect the PC and the bottom Type-C0 port of the development board with a Type-C cable.
3. Hold down the Recovery button on the board and reboot it.
4. Verify that the tool detects the board in flashing mode.
5. Select the previously built `boot.img`, check the box before the boot option, and click Run to flash; the board reboots automatically when finished.

## 4. Function Test
Search for the CAN node on the development board using `ifconfig -a`.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/spi-to-can/ok3562-5-10-196-adapting-the-mcp2518-canfd-module-en/d18_img003.png)

You should see the generated `can0` node.

This test uses two boards, OK3562 and OK3568, to send and receive CAN data between their `can0` interfaces.

### a. OK3562 Receives Data
1. Set the bitrate of `can0`.

```bash
ip link set can0 type can bitrate 500000
```

2. Bring up `can0` and configure it as a server to receive data.

```bash
ifconfig can0 up 	// Bring up the can0 device
candump can0&		// Configure the can0 device as the server
```

 ![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/spi-to-can/ok3562-5-10-196-adapting-the-mcp2518-canfd-module-en/d18_img004.png)

3. Configure `can0` on the OK3568 as a client to send messages to `can0` on the OK3562.

```bash
ifconfig can0 down
ip link set can0 up type can bitrate 500000
ifconfig can0 up
cansend can0 123#1122334aabbccd		// Send a message
```

 ![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/spi-to-can/ok3562-5-10-196-adapting-the-mcp2518-canfd-module-en/d18_img005.png)

4. The OK3562 receives the message from the OK3568. Note: the error shown in the figure above is an MCP2518 driver message and does not affect communication in this test.

### b. OK3562 Sends Data
1. Set the bitrate as above; use the `cansend` command to send data.
2. Configure the OK3568 as the receiving server in the same way as the OK3562.

```bash
ifconfig can0 down
ip link set can0 up type can bitrate 500000
ifconfig can0 up
candump can0&
```

 ![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/spi-to-can/ok3562-5-10-196-adapting-the-mcp2518-canfd-module-en/d18_img006.png)

‍

The above is the complete process of adapting and testing the MCP2518 module on the OK3562. For any questions, contact Forlinx technical support.

‍
