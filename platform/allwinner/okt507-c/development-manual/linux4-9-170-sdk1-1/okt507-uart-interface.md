# OKT507 UART Interface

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
| 13/03/2022 | V1.0 | Initial Version |
| 28/10/2022 | V1.1 | Renamed the application note from "Serial Port Multiplexing Method" to "UART Interface". |
| 23/11/2022 | V1.2 | Added "Changing UART from Four-Wire to Two-Wire". |
| 23/12/2022 | V1.3 | Added the CH340 driver porting method. |

## Overview

This document introduces the UART interface on the OKT507-C development board; users can refer to it for operation.

## I. UART Multiplexing Method

This document briefly illustrates reusing `uart2` on T507, using one group of pins that can be multiplexed to UART2 as an example. Modify the specific pins according to your actual hardware.

### 1. Determining the Pins to Use

PG15 ---> UART2-TX

PG16 --->UART2-RX

### 2. Disabling the Default Configuration of the Selected Pins

PG15 and PG16 default to I2C4 (`twi4`) pins; disable their default function (confirm the default pin function from the board hardware schematic).

```text
vi kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-uart-interface/1729559905682_8f2fa6a5_872d_43b6_bd6b_5cc59b76b435.png)

### 3. Enabling the UART Function

Open/add the configuration for the function to be multiplexed (here UART2), and change the UART2 node from `disabled` to `okay`.

```text
vi kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1.dtsi
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-uart-interface/1729559905990_57285a47_e4e8_4f36_a5bc_2e507009acc9.png)

### 4. UART Pin Settings

In the figure above, `pinctrl-0 = <&uart2_pins_a>;` and `pinctrl-1 = <&uart2_pins_b>;` define the UART2 pins; configure the pins to be used in the corresponding device tree.

```text
vi kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1-pinctrl.dtsi
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-uart-interface/1729559906368_c68624b6_8361_4f6d_98f4_d3e7f9bf2ac0.png)

### 5. Rebuilding

Refer to the compilation manual to rebuild the image. After flashing, `ttyS2`-related nodes are created under `/dev`.

### 6. Testing

Refer to the serial test section of the User Manual for the test method.

## II. Changing UART from Four-Wire to Two-Wire

The Bluetooth & Wi-Fi combo module on the OKT507-C board uses the four-wire mode of UART1 (PG6, PG7, PG8, PG9). If the customer does not use Bluetooth and wants the two-wire mode of UART1 (PG6, PG7), make the following device tree changes.

### 1. Modifying the Device Tree

#### 1) Modifying `OKT507-C-Common.dtsi`

```text
vi OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi
```

Change `okay` to `disabled`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-uart-interface/1729559906609_923c77e2_e862_4225_86c5_c71faf667d4d.png)

#### 2) Modifying `sun50iw9p1.dtsi`

```text
vi OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1.dtsi
```

Change `4` to `2`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-uart-interface/1729559906857_89553079_0c34_44fd_9982_9f25c4042f3c.png)

#### 3) Modifying `sun50iw9p1-pinctrl.dtsi`

```text
vi OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1-pinctrl.dtsi
```

Remove the pins used for flow control.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-uart-interface/1729559907064_ae5bb39c_81c1_49ba_9a3b_4691a397cde5.png)

## III. Porting the CH340 Driver

Note: this driver was tested only with 9600 baud, 8 data bits, 1 stop bit, and no parity. Modify it yourself for other requirements.

### 1. Direct Porting Method

#### 1) Configuration Before Building

First download the CH340 driver source from [http://www.wch.cn/download/CH341SER_LINUX_ZIP.html](http://www.wch.cn/download/CH341SER_LINUX_ZIP.html).

There is a `Makefile` in the driver source path; modify the kernel source path in that file according to your actual setup.

```text
vi CH341SER_LINUX/CH341SER_LINUX/Makefile
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-uart-interface/1729559907325_ea3c3d31_4010_4410_bfd0_7650c2ce57cb.png)

You can also change it to `obj-y += ch34x.o` to build directly into the kernel. For the build command, set `ARCH=arm64` and `CROSS_COMPILE` to the prefix of your platform's cross-compilation toolchain.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-uart-interface/1729559907588_fc27beed_824f_4e68_a8fe_39099623ab16.png)

#### 2) Building

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-uart-interface/1729559907858_60acc757_77e9_4a0f_9ef0_8cb965d05be2.png)

Copy the resulting file to the board and load it.

#### 3) Running on the Board

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-uart-interface/1729559908127_f8db316a_d976_43b3_a959_d85601b3335c.png)

## Attachments
