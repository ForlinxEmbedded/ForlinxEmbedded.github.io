# OK3588 5.10.209 Buildroot Adapting the MCP2518

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 03/04/2026 | V1.0 | Initial release |

## Overview

This manual describes how to adapt the MCP2518 on OK3588 5.10.209 Buildroot. It also applies to the 5.10.66 kernel and Ubuntu systems.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 03/04/2026 | V1.0 | Initial release |

## 1. Device Tree Modification

Run `vi arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi`.

Add the clock.

```shell
+       mcp2518_clk: mcp2518-clk {
+            compatible = "fixed-clock";
+            #clock-cells = <0>;
+            clock-frequency = <40000000>;
+    };

```

![](https://cdn.nlark.com/yuque/0/2026/png/45411062/1775177581255-70d93fcc-5d07-40cd-90bf-58baa2660e89.png)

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

![](https://cdn.nlark.com/yuque/0/2026/png/45411062/1775177799291-5f6beb9f-8ce4-4df8-a26e-15b8de955ddb.png)

![](https://cdn.nlark.com/yuque/0/2026/png/45411062/1775177803166-1f26dcc0-824f-4295-b967-779814dc67c7.png)

The figure above uses a GPIO as the chip-select enable signal for the MCP2518. To use the native chip-select signal instead, add the chip-select pin in pinctrl, as shown below.

![](https://cdn.nlark.com/yuque/0/2026/png/45411062/1775178055892-0f717253-6b42-4758-951e-95842ef4a914.png)

Note that the native chip select and `reg` must correspond: cs0 corresponds to `reg = 0` and cs1 to `reg = 1`.

![](https://cdn.nlark.com/yuque/0/2026/png/45411062/1775178155857-e336c658-27b7-422d-9bac-369cd438b97f.png)

Do not create pin-multiplexing conflicts.

Add the configuration for the MCP2518 to the defconfig.

Run `vi arch/arm64/configs/OK3588-C-linux_defconfig`.

```shell
CONFIG_CAN_MCP251XFD=y
CONFIG_CAN_MCP251XFD_SANITY=y
```

## 2. Functional Testing and Troubleshooting

2.1 After compiling the kernel separately, flash the image.

Run `ifconfig can* up` to check whether the interface can be brought up (`*` corresponds to the MCP2518 CAN node).

2.2 If it cannot be brought up, check whether the driver was registered successfully.

Run `dmesg | grep -i mcp`.

![](https://cdn.nlark.com/yuque/0/2026/png/45411062/1775178704595-48b2d8e2-8b92-48f0-a435-30b496cb9d55.png)

2.3 If `failed to detect mcp2518` appears as in the figure above, check for multiplexing conflicts.

Run `dmesg | grep -i pinctrl`.

2.4 Check whether the IO pin is at 3.3 V.

![](https://cdn.nlark.com/yuque/0/2026/png/45411062/1775178841967-feae3673-bd20-4807-8847-4de4c17bc7b4.png)

If the pin is at 1.8 V, a voltage-level converter is required.

2.5 If the CAN node can be brought up and down normally but cannot communicate with other CAN nodes and reports a `no buffer` error, check whether other CAN nodes exist on the CAN bus. If not, connect another CAN device. Alternatively, check the RX and TX circuits on the CAN transceiver.
