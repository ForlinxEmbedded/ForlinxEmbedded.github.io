# OKT153-S SPI Interface Adaptation (Linux 5.10.198)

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
| — | V1.0 | Initial Version |

## Overview

This document mainly applies to Forlinx T153 platforms running linux5.10.198. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## **1. Pin Multiplexing**

Open the device tree `device/config/chips/t153/configs/okt153_emmc/linux-5.10-origin/OKT153-S-Linux.dts`. Under the `&pio` node you can see the `spi3` pin configuration; by default PB0, PB1, PB2, and PB3 are used, corresponding to `SPI3-CS0`, `SPI3-CLK`, `SPI3-MOSI`, and `SPI3-MISO` respectively. The first two functions are for `spi3`, and the last entry is the pin state when `spi3` is disabled.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-spi-adaptation-linux5-10-198/1786929266508_c30be14f_a15a_4587_b5db_09b92ac29f60.png)

To determine which pins `spi3` uses, see the *FET153-S Core Board Pin Function and Multiplexing Reference Table* in the hardware documentation. Searching for `spi3` lists all pins with the `spi3` function. The default selection is PB0–3; other options include PB11–14 and PF2–5, plus two chip-select pins PB4 and PB5 for CS1 and CS2. Confirm which pin group is used according to the hardware design.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-spi-adaptation-linux5-10-198/1786931854182_18647fac_0e3e_45bd_bc51_3ccaaebafb0e.png)

If you do not want to use PB0–3 and prefer other pins, first check the original functions of those pins. For example, PF2–5 is used by `sdc0`, which affects flashing and is generally unavailable. PB11–14 is originally used by `twi5`, `irrx2`, and Bluetooth; to use them for `spi3`, disable those functions first so that pin functions do not conflict.

Note: only chip-select pins supported in the table can be used. To use a regular I/O as chip select, a vendor patch is required (account registration needed); refer to [https://open.allwinnertech.com/#/faq/0/show?faqId=1560&menuID=17](https://open.allwinnertech.com/#/faq/0/show?faqId=1560&menuID=17).

## **2. Calling the Interface**

The `spi3` enable configuration is shown in the figure. The corresponding `spidev3.0` node is created under `/dev` on the board. To enable another SPI interface, change `disabled` to `okay` under the desired node, but note that some SPI devices are already registered by default. For example, `spi0` is registered for NAND on the core board; changing it will make the NAND core board unusable.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok153-s/development-manual/interface-usage/okt153-s-spi-adaptation-linux5-10-198/1786932323449_a62bf546_226e_485f_ad17_ef9ba3b08405.png)

## 3. Test Method

After a full build and flashing to the board, the `spidev3.0` node appears, which is `spi3`. For testing, see [4.29 SPI Test](https://forlinx-book.yuque.com/pxh4d1/ok153/5d5a3114621e8bef170d26d6d23b4d60#SrSpE).
