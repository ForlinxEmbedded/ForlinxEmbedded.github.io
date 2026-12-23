# OK3588 5.10.209 Buildroot Adapting the MCP2518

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
| 2026/04/03 | V1.0 | Initial release |

## Overview

Adapting the MCP2518 on the OK3588 5.10.209 Buildroot; also applies to the 5.10.66 kernel and Ubuntu systems.

## 1. Device Tree Modification
vi arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi

Add the clock.

```shell
+       mcp2518_clk: mcp2518-clk {
+            compatible = "fixed-clock";
+            #clock-cells = <0>;
+            clock-frequency = <40000000>;
+    };

```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/spi-to-can/ok3588-5-10-209-buildroot-adapting-the-mcp2518-en/d21_img001.png)

Add the SPI node and interrupt node.

```shell
+&spi4 {
+       pinctrl-names = "default";
+       pinctrl-0 = <&spi4m0_pins>;
+       status = "okay";
+       cs-gpios = <&gpio1 RK_PC4 GPIO_ACTIVE_LOW>;
+       spi@0{
+                       compatible = "microchip,mcp2518fd";
+                       reg = <0>;
+                       clocks = <&mcp2518_clk>;
+                       pinctrl-names = "default";
+                       pinctrl-0 = <&mcp2518_irq_pins>;
+                       spi-max-frequency = <20000000>;
+                       interrupts-extended = <&gpio1 RK_PA7 IRQ_TYPE_LEVEL_LOW>;
+       };
+};
```

```shell
&pinctrl {
-
+       mcp2518 {
+               mcp2518_irq_pins:mcp2518_irq_pins {
+                       rockchip,pins = <1 RK_PA7 RK_FUNC_GPIO &pcfg_pull_none>;
+               };
+    };

```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/spi-to-can/ok3588-5-10-209-buildroot-adapting-the-mcp2518-en/d21_img002.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/spi-to-can/ok3588-5-10-209-buildroot-adapting-the-mcp2518-en/d21_img003.png)

The figure above uses a GPIO as the chip-select enable signal for the MCP2518. To use the native chip select, add the chip-select pin to `pinctrl`.

As shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/spi-to-can/ok3588-5-10-209-buildroot-adapting-the-mcp2518-en/d21_img004.png)

Also note that the native chip select must correspond to `reg`: cs0 corresponds to `reg = 0`, cs1 corresponds to `reg = 1`.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/spi-to-can/ok3588-5-10-209-buildroot-adapting-the-mcp2518-en/d21_img005.png)

**Note: Avoid pin multiplexing conflicts.**

Add the MCP2518 configuration to the defconfig file.

vi arch/arm64/configs/OK3588-C-linux_defconfig

```shell
CONFIG_CAN_MCP251XFD=y
CONFIG_CAN_MCP251XFD_SANITY=y
```

## 2. Function Test and Troubleshooting
2.1 Build the kernel separately and flash the image.

Run `ifconfig can* up` to check whether the node can be brought up (`*` is the MCP2518 CAN node).

2.2 If it cannot be brought up, check whether the driver was registered successfully.

dmesg | grep -i mcp

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/spi-to-can/ok3588-5-10-209-buildroot-adapting-the-mcp2518-en/d21_img006.png)

2.3 If you see "failed to detect mcp2518" as shown above, check for pin multiplexing conflicts.

dmesg | grep -i pinctrl

2.4 Check whether the I/O pin voltage is 3.3V.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/spi-to-can/ok3588-5-10-209-buildroot-adapting-the-mcp2518-en/d21_img007.png)

If the pin is 1.8V, add a voltage level translator.

2.5 If the CAN node can be brought up and down normally but cannot communicate with other CAN nodes and reports a "no buffer" error, check whether other CAN nodes are present on the CAN bus; if not, connect another CAN device. Also check the RX/TX circuitry of the CAN transceiver.
