# OKT507 I2C Interface

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKT507-C platforms running Linux 4.9.170. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 26/04/2024 | V1.0 | Initial Version |

## Overview

This document introduces how to use the I2C interface on the OKT507-C development board; users can refer to it for operation.

## OKT507 I2C Function Multiplexing

### I. Software Modification

#### 1 Selecting Pins

By checking the hardware pin multiplexing table, you can find which pins can be multiplexed as I2C. Here we choose a group of pins that is easy to test: UART5 can be multiplexed as I2C2.

| Pin Name | Default Function | Function as I2C |
| --- | --- | --- |
| PH2 | UART5-TX | TWI2_SCK |
| PH3 | UART5-RX | TWI2_SDA |

#### 2 Related Device Trees

The device trees used in this task are as follows:

kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi

kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1.dtsi

#### 3 Removing the Original Configuration of Selected Pins

First disable the default UART5 function of the selected pins by opening the `OKT507-C-Common.dtsi` device tree.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-i2c-interface/1719970631133_31082601_3915_48ef_8182_e64071613abd.png)

Open the `sun50iw9p1.dtsi` device tree.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-i2c-interface/1719970631378_e95cd02c_9521_4fd3_bce7_9957efbba6aa.png)

In addition, the OV5640-DVP camera also uses I2C2. Although it uses a different pin group, the I2C2 bus name is already occupied.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-i2c-interface/1719970631644_3e8ff4ed_6278_4d43_802e_4706a3be8853.png)

Therefore, you need to release this occupation in the device tree; open `OKT507-C-Common.dtsi`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-i2c-interface/1719970631969_d19c906d_86b5_41c1_988a_32b7b11d94d5.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-i2c-interface/1719970632172_b150185d_7f56_4818_abea_335f624ad79b.png)

#### 4 Configuring I2C2

After releasing all occupations, define the I2C2 node in the device tree. Open `OKT507-C-Common.dtsi` and add the following node:

```text
twi2: twi@0x05002800{
    clock-frequency = <200000>;
    status = "okay";
};
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-i2c-interface/1719970632514_f47405a2_d63e_4451_a31f_338a1f05bae3.png)

Then compile the kernel, package the image, and flash it.

### II. Hardware Modifications

Note that on the Forlinx baseboard, PH2 and PH3 are used by the UART interface and have no pull-up resistors. After multiplexing them as I2C2, two 10 kΩ pull-up resistors must be added to the clock line and data line; otherwise the following error is reported when reading the bus:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-i2c-interface/1719970632740_16a23efe_4cf8_4952_9238_92bd1614f61e.png)

### III. Test Results

You can use `i2ctools` to inspect I2C2 information. The figure shows the result after successful configuration; since no devices are attached to I2C2, the information at each address is `--`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-i2c-interface/1719970633143_a0061902_39bc_4dff_bacc_779cf7fec291.png)
