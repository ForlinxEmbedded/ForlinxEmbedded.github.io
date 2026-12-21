# OK3588 5.10.209 Buildroot Setting the Default GPIO State for the TCA6424

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 08/06/2026 | V1.0 | Initial release |

## Overview

This manual describes how to set the default GPIO state of the TCA6424 on OK3588 5.10.209 Buildroot.

## Requirements

Set the default state of the TCA6424 GPIOs.

Control P05 to output a high level by default.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-setting-default-gpio-state-tca6424-en/1780908374910_3602c92b_3703_4e88_8b83_1462d51c7792.png)

```shell
extio: tca6424@23 {
		compatible = "ti,tca6424";
		reg = <0x23>;
		interrupt-parent = <&gpio1>;
		interrupts = <RK_PA4 IRQ_TYPE_EDGE_FALLING>;
		gpio-controller;
		pinctrl-0 = <&extio_int_gpio>;
		pinctrl-names = "default";
		#gpio-cells = <2>;
		status = "okay";
		hog5 {
			gpio-hog;                        /* marked as hog */
			gpios = <5 GPIO_ACTIVE_HIGH>;
			output-high;                     /* output high */
			line-name = "dsi-power";         /* optional, custom name */
    	};
	};
```
