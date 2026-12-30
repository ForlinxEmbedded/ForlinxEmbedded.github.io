# OK3588 5.10.66 Buildroot Changing 1 PCIe 3.0 x4 into 2 PCIe 3.0 x2

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 03/03/2025 | V1.0 | Initial release |

## Overview

Target Platform: OK3588 Linux5.10.66 Target file: kernel/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi The OK3588-C-common.dtsi is configured with a PCIe3x4 interface by default. This document is primarily intended for test scenarios where the PCIe3x4 interface needs to be divided into two PCIe3x2 interfaces, or where the PCIe3.0 interface is designed with only one clock.

## 1. Introduction

:::info
For user-made baseboards, change the PCIe3x4 interface to a configuration with two PCIe3x2 interfaces.

:::

### 1.1 Objectives

In the hardware design, two PCIe 3x2 interfaces need to be designed, or in the clock input design of the PCIe 3.0 interface, only one PCIe input clock is designed. In the absence of another input, the kernel crashes at startup.


## 2. Modification Method
Edit the kernel/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi file

```javascript
&pcie30phy {
	rockchip,pcie30-phymode = <PHY_MODE_PCIE_NANBNB>;
	status = "okay";
};

&pcie3x2 {
 reset-gpios = <&gpio4 RK_PB0 GPIO_ACTIVE_HIGH>;
 vpcie3v3-supply = <&vcc3v3_pcie30>;
 status = "okay";
};

&pcie3x4 {
	reset-gpios = <&gpio4 RK_PB6 GPIO_ACTIVE_HIGH>;
	memory-region = <&dma_trans>;
	vpcie3v3-supply = <&vcc3v3_pcie30>;
	status = "okay";
};

```

As can be seen, the PCIe30PHY first needs to be enabled in 2x2 split mode, i.e., PHY_MODE_PCIE_NANBNB mode.

For two-lane PHYs, an additional PCIe controller, PCIe 3x2, needs to be enabled.

## 3. Verification Method
Compile, then burn.

```bash
forlinx@ubuntu20:~/3588/OK3588-linux-fs$ sudo ./build.sh
```
