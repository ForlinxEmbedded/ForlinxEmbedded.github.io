# OKT507 UART Interface (Linux Application Note)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKT507-C platforms running Forlinx Desktop 18.04. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 13/03/2022 | V1.0 | Initial Version |
| 28/10/2022 | V1.1 | Renamed the application note from "Serial Port Multiplexing Method" to "UART Interface". |
| 01/07/2024 | V1.2 | Removed the 1 Mbaud support method because of known issues. |

## Overview

This document introduces the UART interface on the OKT507-C development board; users can refer to it for operation.

## I. UART Multiplexing Method

This document briefly illustrates reusing `uart2` on T507, using one group of pins that can be multiplexed to UART2 as an example. Modify the specific pins according to your actual hardware.

## 1. Determining the Pins to Use

PG15 ---> UART2-TX

PG16 ---> UART2-RX

## 2. Disabling the Default Configuration of the Selected Pins

PG15 and PG16 default to I2C4 (`twi4`) pins; disable their default function (confirm the default pin function from the board hardware schematic).

```text
vi /kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719968084012-2a547a51-1ae4-4928-95ca-f49bec56526e.png)

## 3. Enabling the UART Function

Open/add the configuration for the function to be multiplexed (here UART2), and change the UART2 node from `disabled` to `okay`.

```text
vi /kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1.dtsi
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719968084322-7624e086-681e-42de-ae47-47cb8e70c81c.png)

## 4. UART Pin Settings

In the figure above, `pinctrl-0 = <&uart2_pins_a>;` and `pinctrl-1 = <&uart2_pins_b>;` define the UART2 pins; configure the pins to be used in the corresponding device tree.

```text
vi /kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1-pinctrl.dtsi
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719968084595-2087ff4d-ec40-48e4-abc3-1a0d45bbb5aa.png)

## 5. Rebuilding

Refer to the compilation manual to rebuild the image. After flashing, `ttyS2`-related nodes are created under `/dev`.

## 6. Testing

Refer to the serial test section of the User Manual for the test method.

## II. Changing UART from Four-Wire to Two-Wire

The Bluetooth & Wi-Fi combo module on the OKT507-C development board uses the 4-wire mode of UART1 (PG6, PG7, PG8, PG9). If the customer does not use Bluetooth and uses the 2-wire mode of UART1 (PG6, PG7), make the following modifications in the device tree.

## 1. Modifying the Device Tree

### 1) Modifying `OKT507-C-Common.dtsi`

```text
vi OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi
```

Change `okay` to `disabled`.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719968084826-87a059d3-fbca-4b7c-a984-11ea6d15abb9.png)

### 2) Modifying `sun50iw9p1.dtsi`

```text
vi OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1.dtsi
```

Change 4 to 2.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719968085062-9817169a-f174-4032-ac20-511153150b88.png)

### 3) Modifying `sun50iw9p1-pinctrl.dtsi`

```text
vi OKT507-linux-sdk/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1-pinctrl.dtsi
```

Remove the pins related to flow control.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719968085270-1a35e1d4-9ad1-48e8-a19c-6e3ffd12f5e9.png)
