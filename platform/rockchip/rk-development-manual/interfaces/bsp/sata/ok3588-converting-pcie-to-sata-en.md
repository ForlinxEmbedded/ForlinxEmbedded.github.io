# OK3588 Converting PCIe to SATA

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 06/03/2026 | V1.0 | Initial release |

## Overview

Target file: kernel/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi This article describes how to change PCIe to SATA through device tree configuration on the OK3588 platform.

## Hardware Requirements:
FIT-PCIE-SATA V1.0 adapter board (converts PCIe 2.0 interface to dual SATA 2.0 ports)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/sata/ok3588-converting-pcie-to-sata-en/1731047109582_efe9dd1f_4869_4224_97f6_bac46a856251.jpeg)

## Software Requirements:
**Modify the Device Tree**

**OK3588_Linux_fs/kernel/arch/arm64/boot/dts/rockchip/OK3588-C-common.dtsi**

**Note: Blue text indicates fields that need to be modified or added manually**

<font style="color:#DF2A3F;">Note: reset-gpios and assigned-clock-rates do not need to be configured</font>

### Disable the PCIe 2.0 function and add the SATA1 function description.
```shell
/*
&pcie2x1l0 {
        reset-gpios = <&gpio4 RK_PA5 GPIO_ACTIVE_HIGH>;
        vpcie3v3-supply = <&vcc3v3_pcie20>;
        status = "okay";
};
*/
&sata1{
        reset-gpios = <&gpio4 RK_PA5 GPIO_ACTIVE_HIGH>;
        assigned-clock-rates = <100000000>;
        status = "okay";
};
```

### Disable the USB 3.0 function and add the SATA2 function description
```shell
&sata2{
    reset-gpios = <&gpio1 RK_PC6 GPIO_ACTIVE_HIGH>;
    assigned-clock-rates = <100000000>;
    status = "okay";
};

&usbhost3_0 {
        status = "disabled";
};

&usbhost_dwc3_0 {
        status = "disabled";
};
```

### Disable the WiFi PCIe function and add the SATA0 function description
```shell
&pcie2x1l2 {
    reset-gpios = <&gpio3 RK_PD1 GPIO_ACTIVE_HIGH>;
    status = "disabled";
};

&sata0{
    reset-gpios = <&gpio3 RK_PD1 GPIO_ACTIVE_HIGH>;
    assigned-clock-rates = <100000000>;
    status = "okay";
};
```
