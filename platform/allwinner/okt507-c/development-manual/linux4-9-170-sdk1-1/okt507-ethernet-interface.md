# OKT507 Ethernet Interface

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
| 27/06/2022 | V1.0 | Initial Version |
| 20/06/2023 | V1.1 | Added the testphy tool. |

## Overview

This document introduces the Ethernet interface on the OKT507-C development board; users can refer to it for operation.

## I. Introduction

### Brief Description

The purpose of this document is to help customers accelerate product development. Due to limited capacity, any materials and information provided during service are for reference only; customers may choose not to use them or modify them on their own. The company makes no warranty of completeness or reliability and assumes no liability for any special, incidental, or indirect losses arising from customer use for any reason.

## II. Debugging Ethernet Latency

1. The NIC can be pinged, but `iperf3` traffic testing shows significantly lower bandwidth. How to tune the MAC-to-PHY delay to keep bandwidth stable.

2. Adjusting the MAC-side delay

The corresponding register address is: ![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-ethernet-interface/1728437075045_12d75a82_3b5a_4214_978a_19178704320e.png)

Enter the system and check register `0x3000030`: bits 12–10 are `TX_DELAY` and bits 9–5 are `RX_DELAY`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-ethernet-interface/1728437075280_cd95861c_1b6b_48be_8f53_b57890ed5445.png)

The specific commands are as follows:

```text
root@forlinx:/# cd /sys/class/sunxi_dump/
root@forlinx:/sys/class/sunxi_dump# echo 0x3000030 > dump
root@forlinx:/sys/class/sunxi_dump# cat dump
0x00051e06 /*tx_delay is 7, rx_delay is 16*/
           /*tx_delay changed to 6, rx_delay is 15*/
root@forlinx:/sys/class/sunxi_dump# echo 0x3000030 0x519e6 > write
root@forlinx:/sys/class/sunxi_dump# cat dump
0x000519e6
```

Modify accordingly in the device tree `arch/arm64/boot/dts/sunxi/OKT507-C-Common.dtsi`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-ethernet-interface/1728437075482_485d3fdf_b05d_4adf_9eec_4e68edebfa41.png)

3. Adjusting the PHY-side delay

A source program that reads PHY registers over the MDIO bus was found online and compiled as `testphy`.

Note: the `testphy` tool is in the Ethernet interface path of the application note; copy it to the board and grant execute permission.

Taking RTL8211F as an example.

The `Rxdelay` modification is as follows:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-ethernet-interface/1728437075840_057e89ed_8596_449d_9013_a18e5420f625.png)

Copy `testphy` to `/` via USB flash drive.

The command is as follows:

```text
root@forlinx:/# cp /run/media/sda1/testphy /
root@forlinx:/# /testphy eth0 0x1f 0xd08 /*set the corresponding page to 0xd08*/
write phy addr: 0x0  reg: 0x1f  value : 0xd08

root@forlinx:/# /testphy eth0 0x11
read phy addr: 0x0  reg: 0x11   value : 0x9

root@forlinx:/# /testphy eth0 0x11 0x109 /* set page 0xd08, reg 17 bit[8] to 1 */
write phy addr: 0x0  reg: 0x11  value : 0x109
```

Corresponding driver modification: in `drivers/net/phy/realtek.c`, modify `rtl8211f_config_init` (rxdelay is already added by default depending on the PHY interface type; modify on that basis).

```text
phy_write(phydev, RTL8211F_PAGE_SELECT, 0xd08);
reg = phy_read(phydev, 0x11);
reg |= RTL8211F_TX_DELAY;
phy_write(phydev, 0x11, reg);
```

## Attachments
