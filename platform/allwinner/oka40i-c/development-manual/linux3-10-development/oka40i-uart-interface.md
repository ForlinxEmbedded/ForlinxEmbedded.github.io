# OKA40i UART Interface Application Note

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKA40i-C platforms running Linux 3.10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 12/03/2021 | V1.0 | Initial Version |
| 31/08/2021 | V1.1 | Tested the supported baud rates. |
| 29/06/2024 | V1.2 | Adjusted the supported baud rates. |

## Overview

This document introduces the UART interface on the OKA40i-C development board; users can refer to it for operation.

## Modifying the UART Baud Rate

When the default UART baud rate does not meet your requirements, you need to change it, but you may find that some standard baud rates cannot be used. How can these baud rates be enabled?

Changing the UART baud rate to 1000000 is used as an example below.

Allwinner lists the mapping between clock and UART baud rate in the UART driver; to use a specific baud rate, a corresponding clock is required. The driver is `lichee/linux-3.10/drivers/tty/serial/sunxi-uart.c`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-uart-interface/1719622333045_a591012d_223d_4066_9db0_9fe024736aaf.png)

According to the driver, you can modify the APB2 clock to control the supported UART baud rates. The following table lists values confirmed to work by testing only the APB2 clock modification (380400 could not be tested due to the test tool).

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-uart-interface/1719622555798_0a1a585d_0eaa_4a3c_b049_745dbeebcaa9.png)

To use a 1 Mbaud rate, set the APB2 clock to `31578947` or `46153846`.

For example, select `46153846`, which supports more baud rates, as the clock.

Open the clock device tree file: `lichee/linux-3.10/arch/arm/boot/dts/sun8iw11p1-clk.dtsi`.

Change the parent clock of APB2 to `clk_pll_periph0x2` and set the clock frequency to `46153846`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-uart-interface/1719622333248_7570379e_8698_4954_99db_a0a2240888c8.png)

Rebuild and flash the image, then test the UART with the baud rate set to 1000000.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-uart-interface/1719622333484_2d395882_ed9c_43a1_be5d_dab0f0965d08.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-uart-interface/1719622333709_a09e1d34_d879_4c52_886f_9cf078859324.png)

Notes:

APB2 also supplies the clock for I2C; after modification, verify whether it affects devices on the I2C bus.

For higher baud rates, the parent clock of APB2 may not be able to supply the required APB2 frequency, so you need to select a different parent clock, as shown in the figure below.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-uart-interface/1719622333927_d7c67d61_4467_4a9d_af9c_482dd9ca2758.png)
