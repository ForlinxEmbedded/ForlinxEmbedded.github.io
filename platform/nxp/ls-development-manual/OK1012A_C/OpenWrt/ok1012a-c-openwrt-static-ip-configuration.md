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

![](https://cdn.nlark.com/yuque/0/2024/jpeg/43856062/1727574270279-a46f9c16-aec7-499a-89fb-442ce9ca2370.jpeg)

2. Modify the configuration of the eth1 interface as follows (users may set a specific IP address according to their own requirements)

![](https://cdn.nlark.com/yuque/0/2024/jpeg/43856062/1727574308896-89f3bfd0-27d8-47d7-8461-5b39d60a3cfa.jpeg)

3. Save and exit, then reboot the development board for verification

![](https://cdn.nlark.com/yuque/0/2024/jpeg/43856062/1727574343282-516184f8-4c92-4039-9d5a-3a1190a0919b.jpeg)

At this point, the development board can successfully ping devices on the same subnet; you can also use the `iperf3` tool to test the effective bandwidth.
