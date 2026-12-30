# OKT507 UART Interface (Android)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKT507-C platforms running Android 10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 27/10/2022 | V1.0 | Initial Version |

## Overview

This document introduces how to use the UART interface on the OKT507-C development board; users can refer to it for operation.

## UART Multiplexing Method

This document briefly illustrates reusing `uart2` on T507, using only one group of pins that can be multiplexed to UART2 as an example. Modify the specific pins according to your actual hardware.

UART multiplexing in Android differs from Linux; modifications are made in two layers.

### I. Kernel Layer Modifications

1. Determine the pins to use.

PG15 ---> UART2-TX

PG16 --->UART2-RX

2. Disable the default configuration of the pins to be used.

PG15 and PG16 default to I2C4 (i.e. `twi4`) pins; disable their default function (verify the default pin functions against the board hardware schematic).

vi OKT507-android-source/longan/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-uart-interface-android/1719391070037_2eb6f67e_061b_4532_b73d_7d1ada5899c6.png)

3. Set the UART function.

Open/add the node configuration for the function to be multiplexed (here UART2) and change the UART2 node from `disabled` to `okay`.

vi OKT507-android-source/longan/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1.dtsi

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-uart-interface-android/1719391070219_856eb356_ae18_442f_ae62_e7309d97c6be.png)

4. Configure the UART pins.

In the figure above, `pinctrl-0 = <&uart2_pins_a>;` and `pinctrl-1 = <&uart2_pins_b>;` define the pins for UART2; configure the pins to be used in the corresponding device tree.

vi OKT507-android-source/longan/kernel/linux-4.9/arch/arm64/boot/dts/sunxi/sun50iw9p1-pinctrl.dtsi

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-uart-interface-android/1719391070434_57fb56c4_180a_4bb7_92e4_3c616fd33631.png)

### II. Android Layer

1. Modify the Android-layer configuration file.

vi android/device/softwinner/mercury-common/ueventd.sun50iw9p1.rc

Refer to the `/dev/ttyS5` configuration in the configuration file and add the `/dev/ttyS2` configuration.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-uart-interface-android/1719391070674_e861d7e7_d9bf_426a_b738_2bb3f1f99755.png)

2. Rebuild.

Refer to the Build Manual to rebuild the image; after flashing, `ttyS2` nodes are generated under `/dev`.

3. Test.

Refer to the serial port test in the User Manual for the test method.

Note: You need to modify the source code of the serial test program `SerialPortTest` yourself, because it supports only `ttyS5` by default. The source code is at `User Materials/Android/Test Programs/SerialPortTest.zip`.
