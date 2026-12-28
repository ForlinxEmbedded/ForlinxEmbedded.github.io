# OKMX8MP Linux 5.4.70 Sharing a 4G Connection via Wi-Fi Hotspot

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

> **Note:** Verified on the OKMX8MP platform. Other platforms and systems may refer to it and make adjustments as needed.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 06/01/2025 | V1.0 | Initial Version |

## Overview

This document describes how to share a 4G data connection through a wireless hotspot on the OKMX8MP Linux 5.4.70 system.

## 1. Principle

To create a hotspot with the 4G module, first establish a 4G dial-up connection and verify that external networks can be pinged. Then configure Wi-Fi forwarding and create a hotspot using the Wi-Fi module in AP mode as described in the user manual.

## 2. Test Method

Because the network node created by the 4G module is `usb0`, change the corresponding part of the `/usr/bin/fltest_hostapd.sh` script to `usb0`, as shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/network-related/okmx8mp-linux5-4-70-4g-module-wifi-hotspot/1719453577550_273a834c_c391_4812_afe9_8d8f86587ac5.png)

Use `iptables` to forward the network from `usb0` to Wi-Fi.

First run `fltest_ec20.sh &` to dial up through the 4G module. After the connection succeeds, run `fltest_hostapd.sh` to enable the onboard Wi-Fi. The 4G hotspot function is now active.

> **Note:**
>
> 1. **Both the 4G module and the Wi-Fi module must have antennas connected; otherwise a weak hotspot signal may prevent clients from connecting or accessing the Internet.**
> 2. The same procedure applies to 5G: set the 4G/5G DIP switch on the development board to ON; the 5G network node is also `usb0`.
> 3. For 4G hotspot setup, refer to section 4.23 of *OKMX8MPQ-C_Qt5.15.0-Linux5.4.70 User Manual*; for AP mode, refer to section 4.10.2 of the same manual.
