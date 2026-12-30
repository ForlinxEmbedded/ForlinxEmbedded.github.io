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

## 1. Determining the Pins to Use

PG15 ---> UART2-TX

PG16 --->UART2-RX

## 2. Disabling the Default Configuration of the Selected Pins

PG15 and PG16 default to I2C4 (`twi4`) pins; disable their default function (confirm the default pin function from the board hardware schematic).

```text
vi kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729559905682-8f2fa6a5-872d-43b6-bd6b-5cc59b76b435.png)

## 3. Enabling the UART Function

Open/add the configuration for the function to be multiplexed (here UART2), and change the UART2 node from `disabled` to `okay`.

```text
vi kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1.dtsi
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729559905990-57285a47-e4e8-4f36-a5bc-2e507009acc9.png)

## 4. UART Pin Settings

In the figure above, `pinctrl-0 = <&uart2_pins_a>;` and `pinctrl-1 = <&uart2_pins_b>;` define the UART2 pins; configure the pins to be used in the corresponding device tree.

```text
vi kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1-pinctrl.dtsi
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729559906368-c68624b6-8361-4f6d-98f4-d3e7f9bf2ac0.png)

## 5. Rebuilding

Refer to the compilation manual to rebuild the image. After flashing, `ttyS2`-related nodes are created under `/dev`.

## 6. Testing

Refer to the serial test section of the User Manual for the test method.

## II. Changing UART from Four-Wire to Two-Wire

The Bluetooth & Wi-Fi combo module on the OKT507-C board uses the four-wire mode of UART1 (PG6, PG7, PG8, PG9). If the customer does not use Bluetooth and wants the two-wire mode of UART1 (PG6, PG7), make the following device tree changes.

## 1. Modifying the Device Tree

### 1) Modifying `OKT507-C-Common.dtsi`

```text
vi OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi
```

Change `okay` to `disabled`.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729559906609-923c77e2-e862-4225-86c5-c71faf667d4d.png)

### 2) Modifying `sun50iw9p1.dtsi`

```text
vi OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1.dtsi
```

Change `4` to `2`.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729559906857-89553079-0c34-44fd-9982-9f25c4042f3c.png)

### 3) Modifying `sun50iw9p1-pinctrl.dtsi`

```text
vi OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1-pinctrl.dtsi
```

Remove the pins used for flow control.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729559907064-ae5bb39c-81c1-49ba-9a3b-4691a397cde5.png)

## III. Porting the CH340 Driver

Note: this driver was tested only with 9600 baud, 8 data bits, 1 stop bit, and no parity. Modify it yourself for other requirements.

## 1. Direct Porting Method

### 1) Configuration Before Building

First download the CH340 driver source from [http://www.wch.cn/download/CH341SER_LINUX_ZIP.html](http://www.wch.cn/download/CH341SER_LINUX_ZIP.html).

There is a `Makefile` in the driver source path; modify the kernel source path in that file according to your actual setup.

```text
vi CH341SER_LINUX/CH341SER_LINUX/Makefile
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729559907325-ea3c3d31-4010-4410-bfd0-7650c2ce57cb.png)

You can also change it to `obj-y += ch34x.o` to build directly into the kernel. For the build command, set `ARCH=arm64` and `CROSS_COMPILE` to the prefix of your platform's cross-compilation toolchain.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729559907588-fc27beed-824f-4e68-a8fe-39099623ab16.png)

### 2) Building

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729559907858-60acc757-77e9-4a0f-9ef0-8cb965d05be2.png)

Copy the resulting file to the board and load it.

### 3) Running on the Board

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1729559908127-f8db316a-d976-43b3-a959-d85601b3335c.png)

## Attachments
