# OK3588 5.10.209 Buildroot Setting the Default IO State of the TCA6424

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
| 2026/06/08 | V1.0 | Initial release |

## Overview

Setting the default IO state of the TCA6424 on the OK3588 5.10.209 Buildroot.

## 1. Requirements
+ Set the default IO state of the TCA6424.

Configure P05 to output a high level by default.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/expanded-io/ok3588-5-10-209-buildroot-setting-the-default-io-state-of-the-tca6424-en/d27_img001.png)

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
			gpio-hog;                        // Mark as hog
			gpios = <5 GPIO_ACTIVE_HIGH>;
			output-high;                     // Output high
			line-name = "dsi-power";         // Optional custom name
    	};
	};
```
