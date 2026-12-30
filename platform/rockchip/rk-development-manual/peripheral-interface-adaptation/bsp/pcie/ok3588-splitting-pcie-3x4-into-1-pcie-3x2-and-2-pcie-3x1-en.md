# OK3588 Splitting a PCIe 3x4 Interface into 1 × PCIe 3x2 and 2 × PCIe 3x1

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 25/12/2026 | V1.0 | Initial release |

## Overview

Target platform: OK3588

Target file: `kernel/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi`

`OK3588-C-common.dtsi` configures a PCIe 3x4 interface by default. This document applies to test scenarios where the PCIe 3x4 interface needs to be split into 1 × PCIe 3x2 and 2 × PCIe 3x1.

## 1. Introduction

Modify the device tree configuration for this hardware design.

![](https://cdn.nlark.com/yuque/0/2026/png/45535139/1798161211123-f771af2c-ce36-48f2-ac65-fb439a5a0bc6.png)

## 2. Modification Method

Edit `kernel/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi`:

```javascript
 &pcie30phy {
-	rockchip,pcie30-phymode = <PHY_MODE_PCIE_AGGREGATION>;
+	rockchip,pcie30-phymode = <PHY_MODE_PCIE_NABINB>;
 	status = "okay";
 };
 
 &pcie3x4 {
+	num-lanes = <2>;
 	reset-gpios = <&gpio4 RK_PB6 GPIO_ACTIVE_HIGH>;
 	memory-region = <&dma_trans>;
 	vpcie3v3-supply = <&vcc3v3_pcie30>;
 	status = "okay";
 };
 
+&pcie3x2 {
+	reset-gpios = <&gpio3 RK_PD4 GPIO_ACTIVE_HIGH>;
+	num-lanes = <1>;
+	vpcie3v3-supply = <&vcc3v3_pcie30>;
+	status = "okay";
+};
+
+&pcie2x1l1 {
+	reset-gpios = <&gpio1 RK_PA7 GPIO_ACTIVE_HIGH>;
+	phys = <&pcie30phy>;
+	vpcie3v3-supply = <&vcc3v3_pcie20>;
+	status = "okay";
+};
```

### Notes

First, split the PCIe 3x4 PHY.

The mode shown in the figure above is **PHY_MODE_PCIE_NABINB**. Pay attention to the comments: P1 means port 1, with P1 listed first and P0 second. If you overlook this, you may mistakenly select `PHY_MODE_PCIE_NANBBI`.

![](https://cdn.nlark.com/yuque/0/2026/png/45535139/1798161306567-859b6ca1-e04d-4e3e-a5d1-9b21757bb977.png)

For the other two 1-lane PHYs, enable two additional PCIe controllers: `pcie3x2` and `pcie2x1l1`.

For `pcie3x4` and `pcie3x2`, add the corresponding lane count declaration: `num-lanes = <x>;`.

The `pcie2x1l1` controller originally points to `comphy2_psu` in the device tree; it must now be reassigned to the `pcie3x4` PHY.

![](https://cdn.nlark.com/yuque/0/2026/png/45535139/1798161912578-5d16d2dd-2113-4e99-bf33-aa851eb226e6.png)

Most importantly, the **`reset-gpios`** field must be updated to the corresponding pin, and pin conflicts must be checked carefully.

## 3. Verification

Build and flash the image:

```bash
forlinx@ubuntu20:~/3588/OK3588-linux-fs$ sudo ./build.sh
```
