# OK3562 5.10.198 Buildroot Adapting the LT8912 MIPI-to-HDMI Module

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
| 2024/12/02 | V1.0 | Initial release |

## Overview

This document describes how to adapt the LT8912B MIPI-to-HDMI converter on the OK3562.

## 1. Modification Method
Refer to `OK3562-C-common.dtsi` and add the LT8912 node under the `i2c1` node, as shown below. The binding between the I2C controller and the device is handled in the driver; the `i2c-bus` property indicates which I2C bus it is bound to. Since the LT8912 has three I2C addresses, any one can be used here; the main I2C address is added in the driver via kernel functions.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-to-hdmi/ok3562-5-10-198-buildroot-adapting-the-lt8912-mipi-to-hdmi-module-en/d13_img001.png)

```text
	lt8912: lt8912@1 {
		compatible = "lontium,lt8912";
		reg = <0x01>;
		i2c-bus = <&i2c1>;
		reset-gpios = <&gpio4 RK_PB1 GPIO_ACTIVE_LOW>;
		status = "okay";
	};
```

The default I2C speed on OK3562 is 400 kHz and must be reduced to 100 kHz or below. Otherwise register writes fail and an error occurs, as shown below:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-to-hdmi/ok3562-5-10-198-buildroot-adapting-the-lt8912-mipi-to-hdmi-module-en/d13_img002.png)

Modifying `OK3562-C-common.dtsi` directly will be overridden by other configuration files, so the modified speed will not take effect. Instead, modify:

`/home/forlinx/3562/OK3562-linux-source/kernel-5.10/arch/arm64/boot/dts/rockchip/OK3562-C-Linux.dts` and control the I2C1 speed at the end of the file.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-to-hdmi/ok3562-5-10-198-buildroot-adapting-the-lt8912-mipi-to-hdmi-module-en/d13_img003.png)

```text
&i2c1 {
    status = "okay";
    clock-frequency = <100000>;
};
```

After changing the speed, build and flash `boot.img`, then check with `dmesg`.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/mipi-to-hdmi/ok3562-5-10-198-buildroot-adapting-the-lt8912-mipi-to-hdmi-module-en/d13_img004.png)

You will see that register addresses are written normally and the HDMI display lights up.

## 2. Procedure
Choose one of the following:

1. Apply the patch directly.

2. Place `lt8912_cp.c` in the `OK3562-linux-source/kernel/drivers/gpu/drm/bridge/` directory and modify the `Makefile`. Add the following line at the end of the `Makefile`:

```text
obj-y += lt8912_cp.o
```

Then follow the modification method above.

[lt8912b-kernel.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2025/patch/58711201/1766106916706-026d5b00-4a8c-479e-b3fd-93cf4b9fed1b.patch)     [lt8912_cp.c](https://forlinx-book.yuque.com/attachments/yuque/0/2025/c/58711201/1766106937385-ef0322d7-b89b-416f-a956-9a65b2a5a24c.c)
