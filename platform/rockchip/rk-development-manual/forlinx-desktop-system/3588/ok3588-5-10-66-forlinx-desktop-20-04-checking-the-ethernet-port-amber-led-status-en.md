# OK3588 5.10.66 Forlinx Desktop 20.04 Checking the Ethernet Port Amber LED Status

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.


## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 2025/11/28 | V1.0 | Initial release |

## Overview

Checking the idle state of the amber Ethernet port LED

## Background
A customer testing the Ethernet port LEDs on Ubuntu 20 reported inconsistent amber LED behavior when no data is being transferred with different peer devices: it stays solid on with some devices and off with others. They want to eliminate this difference.

## Cause

The amber LED is configured to indicate link activity (data transfer). Because the RTL8211F PHY cannot configure the activity indication alone, a link-speed indication must also be added. When configured for activity only, the LED is off when there is no data; when combined with the speed indication, it stays solid on when there is no data.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-66-forlinx-desktop-20-04-checking-the-ethernet-port-amber-led-status-en/d24_img001.png)

The LED has an `EEELCR` register that controls whether Energy Efficient Ethernet (EEE) is enabled. By default EEE is enabled; with EEE active, the amber LED dims when the network is idle. However, whether the link enters idle depends on the hardware settings of both sides: if idle is not entered, the LED remains solid on even without data; if idle is entered, the LED dims when there is no data.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-66-forlinx-desktop-20-04-checking-the-ethernet-port-amber-led-status-en/d24_img002.png)

Rockchip provides an application-layer interface to read and write PHY registers via MDIO. Refer to the figure below and set all bits of the `EEELCR` register to 0; the amber LED will then remain solid on when no data is being transferred.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-66-forlinx-desktop-20-04-checking-the-ethernet-port-amber-led-status-en/d24_img003.png)
