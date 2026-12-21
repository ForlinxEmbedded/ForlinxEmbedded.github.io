# OK3562 5.10.198 Buildroot Adapting the LT8912 MIPI-to-HDMI Converter

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 02/12/2024 | V1.0 | Initial release |

## Modification Method

This document adapts the LT8912B MIPI-to-HDMI converter on OK3562.

Referring to the `OK3562-C-common.dtsi` device tree, add the `lt8912` node under the `i2c1` node as shown. The binding and attachment of the I2C controller and device are handled in the driver; the `i2c-bus` property indicates which I2C bus the device is bound to. Since the LT8912 has three I2C addresses, an arbitrary one is attached here; the primary I2C address is added by a kernel function in the driver.

![lt8912 node under i2c1](https://cdn.nlark.com/yuque/0/2025/png/58711201/1766106643597-aab57cd8-06d8-4b49-8b02-2eec73ad827b.png)

```text
	lt8912: lt8912@1 {
		compatible = "lontium,lt8912";
		reg = <0x01>;
		i2c-bus = <&i2c1>;
		reset-gpios = <&gpio4 RK_PB1 GPIO_ACTIVE_LOW>;
		status = "okay";
	};
```

The native I2C rate of OK3562 is 400 kHz and must be reduced to 100 kHz or lower. Otherwise registers cannot be written and an error similar to the following appears:

![I2C register write error](https://cdn.nlark.com/yuque/0/2025/png/58711201/1766106680761-3fe3d989-0998-43fa-abb2-af3f62ba527b.png)

Changing the rate directly in `OK3562-C-common.dtsi` is overwritten by other configuration files, so the modified rate does not take effect. Instead, edit `/home/forlinx/3562/OK3562-linux-source/kernel-5.10/arch/arm64/boot/dts/rockchip/OK3562-C-Linux.dts` and set the I2C1 rate at the end of the file.

![Setting the I2C1 clock frequency](https://cdn.nlark.com/yuque/0/2025/png/58711201/1766106837206-278af4e9-110a-4e3e-864d-467cee5daa02.png)

```text
&i2c1 {
    status = "okay";
    clock-frequency = <100000>;
};
```

After changing the rate, compile and flash `boot.img`, then check with `dmesg`:

![dmesg output after the rate change](https://cdn.nlark.com/yuque/0/2025/png/58711201/1766106884888-a5959c45-af98-485a-abf3-72d2ad270ace.png)

Addresses can now be written normally and the HDMI screen lights up.

## Applying the Driver

Choose one of the following options:

1. Apply the patch directly.
2. Place `lt8912_cp.c` in `OK3562-linux-source/kernel/drivers/gpu/drm/bridge/`, then modify the `Makefile` by adding the following line at the end:

```text
obj-y += lt8912_cp.o
```

Then apply the modifications described above.

[lt8912b-kernel.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2025/patch/58711201/1766106916706-026d5b00-4a8c-479e-b3fd-93cf4b9fed1b.patch)  [lt8912_cp.c](https://forlinx-book.yuque.com/attachments/yuque/0/2025/c/58711201/1766106937385-ef0322d7-b89b-416f-a956-9a65b2a5a24c.c)
