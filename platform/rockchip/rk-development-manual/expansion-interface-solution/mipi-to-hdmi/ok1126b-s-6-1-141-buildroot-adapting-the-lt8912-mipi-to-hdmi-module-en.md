# OK1126B-S 6.1.141 Buildroot Adapting the LT8912 MIPI-to-HDMI Module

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
| 2026/01/23 | V1.0 | Initial release |

## Overview

This document describes how to adapt the LT8912B MIPI-to-HDMI converter on the OK1126B development board.

## 1. Modification Procedure
1. Place `lt8912_cp.c` in the `OK1126B-linux-source/kernel/drivers/gpu/drm/bridge/` directory.

[lt8912_cp.c](https://forlinx-book.yuque.com/attachments/yuque/0/2026/c/60079601/1769152449710-a04928ec-a8fc-4e1e-91ca-d5f0d2493800.c)

2. Modify the `Makefile` in the current folder. Add the following line at the end of the `Makefile`:

```text
obj-y += lt8912_cp.o
```

3. Refer to `OK1126B-S-common.dtsi` and add the LT8912 node under the `i2c3` node, as shown below. The binding between the I2C controller and the device is handled in the driver; the `i2c-bus` property indicates which I2C bus it is bound to. Since the LT8912 has three I2C addresses, any one can be used here; the main I2C address is added in the driver via kernel functions.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-to-hdmi/ok1126b-s-6-1-141-buildroot-adapting-the-lt8912-mipi-to-hdmi-module-en/d11_img001.png)

```text
		lt8912: lt8912@1 {
    	compatible = "lontium,lt8912";
  		reg = <0x01>;
  		i2c-bus = <&i2c3>;
  		status = "okay";
	};
```

4. After the modification, the screen does not light up and the following message is displayed:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-to-hdmi/ok1126b-s-6-1-141-buildroot-adapting-the-lt8912-mipi-to-hdmi-module-en/d11_img002.png)

This is because the `lt8912_cp.c` driver enables only the `1280x800` mode by default. Therefore, change `OK1126B-S-display.dtsi` to use the `1280x800` mode, as shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-to-hdmi/ok1126b-s-6-1-141-buildroot-adapting-the-lt8912-mipi-to-hdmi-module-en/d11_img003.png)

```text
		disp_timings0: display-timings {
    			native-mode = <&panel_1280x800>;
			panel_1280x800: timing0 {
				hback-porch = <10>;
				hfront-porch = <100>;
				hactive = <1280>;
				hsync-len = <10>;
				vback-porch = <1>;
				vfront-porch = <2>;
				vactive = <800>;
				vsync-len = <20>;
				clock-frequency = <71000000>;  /* Approximate 71 MHz for ~60Hz with these timings */
				vsync-active = <0>;
				hsync-active = <0>;
				de-active = <0>;
				pixelclk-active = <0>;
			};
		};
```


5. Build the kernel; the display should light up normally.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-to-hdmi/ok1126b-s-6-1-141-buildroot-adapting-the-lt8912-mipi-to-hdmi-module-en/d11_img004.png)
