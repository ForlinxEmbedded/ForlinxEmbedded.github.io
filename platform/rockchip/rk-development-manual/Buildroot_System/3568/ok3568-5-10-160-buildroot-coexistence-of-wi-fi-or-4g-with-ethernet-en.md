# OK3568 5.10.160 Buildroot Coexistence of Wi-Fi or 4G with Ethernet

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 08/02/2025 | V1.0 | Initial release |

## 1. Overview
This document describes how to modify the Wi-Fi and 4G scripts so that Wi-Fi or 4G can coexist with Ethernet.

## 2. Modification Method
To resolve the Wi-Fi/Ethernet conflict, delete the configuration shown below from `/usr/bin/fltest_wifi.sh`. The Ethernet interface will then work normally.

![Wi-Fi script configuration](https://cdn.nlark.com/yuque/0/2026/png/58711201/1794379364029-a8908207-42f3-4247-8f7c-cdcc85dccf9d.png)

To resolve the 4G/Ethernet conflict, delete the configuration shown below from `/usr/bin/fltest_quectel.sh`. The Ethernet interface will then work normally.

![4G script configuration](https://cdn.nlark.com/yuque/0/2026/png/58711201/1794379409602-426ee99d-d52d-4d41-9adf-fd8a47ffbddd.png)

Tests show that you can specify a network interface for `ping`. Both interfaces can reach the external network at the same time, or one can access the internal network while the other accesses the external network.
