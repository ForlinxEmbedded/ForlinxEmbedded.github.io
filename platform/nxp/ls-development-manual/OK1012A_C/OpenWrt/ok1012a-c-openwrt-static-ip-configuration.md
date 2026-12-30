# OK1012A-C OpenWrt Static IP Configuration

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Forlinx LS1012 platform. Other platforms may also reference it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 19/03/2024 | V1.0 | Initial Version |

## **1.1 Background**

A customer asked about a 1012 development board with a custom base board running OpenWrt. Because a different PHY chip is used, the customer needed technical support to verify whether Gigabit Ethernet works properly in their modified image. Configuration file names and paths differ from Ubuntu, and there is no documentation on modifying static IP addresses or running related tests.

## **1.2 Solution**

1. After logging in to OpenWrt, edit the configuration file at the following path: `vi /etc/config/network`

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1012A_C/OpenWrt/ok1012a-c-openwrt-static-ip-configuration/1727574270279_a46f9c16_aec7_499a_89fb_442ce9ca2370.png)

2. Modify the configuration of the eth1 interface as follows (users may set a specific IP address according to their own requirements)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1012A_C/OpenWrt/ok1012a-c-openwrt-static-ip-configuration/1727574308896_89f3bfd0_27d8_47d7_8461_5b39d60a3cfa.png)

3. Save and exit, then reboot the development board for verification

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1012A_C/OpenWrt/ok1012a-c-openwrt-static-ip-configuration/1727574343282_516184f8_4c92_4039_9d5a_3a1190a0919b.png)

At this point, the development board can successfully ping devices on the same subnet; you can also use the `iperf3` tool to test the effective bandwidth.
