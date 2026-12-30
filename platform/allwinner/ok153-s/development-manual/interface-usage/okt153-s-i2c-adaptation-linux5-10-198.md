# OKT153-S I2C Interface Adaptation (Linux 5.10.198)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document applies to Forlinx ok153 platforms.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 14/08/2026 | V1.0 | Document Created |

## Overview

This document applies to the OKT153-S platform and describes how to debug and troubleshoot the I2C interface.

## 1. Overview

This section uses a touch chip as an example to describe how to adapt the I2C interface and explains the I2C chip adaptation flow for Forlinx displays. Note that on Allwinner platforms the I2C interface is called the TWI interface, so the term TWI is used below.

### 1.1 Hardware Environment

An OKT153-S development board is used with a Forlinx 10.1-inch LVDS display and a GT928 touch chip.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-i2c-adaptation-linux5-10-198/1786672214167_3c71081f_c607_4793_a4b4_c7dc91b1243f.png)

As shown above, `twi3` is used, corresponding to pins PE7 and PE6. The GT928 address is `0x14`; including the read/write bit gives `0x5d`, but Linux addresses generally exclude the read/write bit.

## 2. Modification Procedure

### TWI Driver Configuration

The default kernel drivers are all enabled. Here we demonstrate how to enable the TWI driver.

Command:

```text
$ ./build.sh menuconfig
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-i2c-adaptation-linux5-10-198/1786672590212_10ff2627_c486_4bef_a86c_7062cef28845.png)

### TWI Device Tree Configuration

Path: `device/config/chips/t153/configs/okt153_emmc/linux-5.10-origin/OKT153-S-Linux.dts`

First check the pin configuration:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-i2c-adaptation-linux5-10-198/1786673094318_b0e21004_e3bc_4838_81b1_3738a3ca338c.png)

The configuration here is correct. If you use other pins that can be multiplexed to `twi3`, change them to your own pins.

Configure the `twi3` node:

```text
&twi3 {
	clock-frequency = <400000>;
	pinctrl-0 = <&twi3_pins_default>;
	pinctrl-1 = <&twi3_pins_sleep>;
	pinctrl-names = "default", "sleep";
	/* For stability and backwards compatibility, we recommend setting 'twi_drv_used' to 1 */
	twi_drv_used = <1>;
	/* twi-supply = <&reg_cldo3>; */
	status = "okay";
  ...
```

Here `clock-frequency` is set to 400 kHz (Fast Mode). If the chip is not recognized, reduce the speed to 100 kHz for troubleshooting.

Also make sure `status` is set to `okay`.

### Adding the GT928 Chip Driver

Command:

```text
./build.sh menuconfig
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-i2c-adaptation-linux5-10-198/1786673622576_3b773223_0b7b_452e_9b39_ce4c5896bee3.png)

Also select `*` (built-in), then save and exit.

### Configuring the GT928 Device Tree

Path: `device/config/chips/t153/configs/okt153_emmc/linux-5.10-origin/OKT153-S-Linux.dts`

```text
&twi3 {
	clock-frequency = <400000>;
	pinctrl-0 = <&twi3_pins_default>;
	pinctrl-1 = <&twi3_pins_sleep>;
	pinctrl-names = "default", "sleep";
	/* For stability and backwards compatibility, we recommend setting 'twi_drv_used' to 1 */
	twi_drv_used = <1>;
	/* twi-supply = <&reg_cldo3>; */
	status = "okay";

pcf8563: rtc@51 {...

rx8010: rx8010@32 {...
};

gt911: gt911@14 {...
};

gt928: gt928@14 {
compatible = "goodix,gt928";
reg = <0x14>;
irq-gpio = <&pio PG 15 GPIO_ACTIVE_HIGH>;
reset-gpio = <&pio PD 23 GPIO_ACTIVE_LOW>;
touchscreen-size-x = <1280>;
touchscreen-size-y = <800>;
touchscreen-swapped-x-y;
status = "disabled";
};
```

The following options need to be configured:

`reg`: the hardware I2C address of the device, described in section 1.1 Hardware Environment.

`irq-gpio`: the touch interrupt signal, used to notify the CPU to fetch touch information.

`reset-gpio`: provides a reset signal to the chip at power-on.

`touchscreen-size-x`: the X-axis resolution.

`touchscreen-size-y`: the Y-axis resolution.

`touchscreen-swapped-x-y`: swap the X and Y axes.

`touchscreen-inverted-x;`: invert the X axis.

`touchscreen-inverted-y;`: invert the Y axis.

`status`: whether the node is enabled. Because this is configured in U-Boot, when debugging touch for another display, change this node to `okay`.

Finally, build normally.
