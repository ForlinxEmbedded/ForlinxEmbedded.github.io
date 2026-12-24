# Network-Related Information

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 07/02/2025 | V1.0 | Initial release |


## Overview

This document introduces methods and reasoning for debugging network issues.

## 1. Network Troubleshooting Approach

Run `ethtool eth0` to check the link status. Typical output:

![ethtool eth0 normal link status](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/general-platform-skills-knowledge/network-related-information-en/1728609009663_7d590bdb_a4db_4a95_ae6a_b1b229145e84.png)

If the low-level status reports a link, the system has detected the Ethernet cable; a connection failure at this point is generally a software configuration issue rather than a hardware issue. Conversely, if the low-level status reports `no`, the cable connection is not detected by software; a connection failure at this point is generally a hardware issue rather than a software issue.

Run `route -n` to check whether the routing table is configured correctly.

Run `ifconfig` or `ip -d -s link show eth0` to check whether the network interface reports packet loss or other errors.

## 2. Reading and Writing PHY Registers

When modifying a PHY register, rebuilding, flashing, and retesting is slow, so you may want to access the PHY register directly. Rockchip provides a control interface for PHY registers that supports direct read and write:

```text
echo 31 0xd04 > /sys/bus/platform/devices/fe2a0000.ethernet/mdio_bus/stmmac-0/stmmac-0\:00/phy_registers
echo 0x10 0x6d68 > /sys/bus/platform/devices/fe2a0000.ethernet/mdio_bus/stmmac-0/stmmac-0\:00/phy_registers
echo 31 0xa42 > /sys/bus/platform/devices/fe2a0000.ethernet/mdio_bus/stmmac-0/stmmac-0\:00/phy_registers
```text
> **Note:** `fe2a0000.ethernet` is the RK3568 GMAC0 address and `fe010000.ethernet` is the GMAC1 address. On other Rockchip platforms, confirm the corresponding MAC address before accessing the `phy_registers` node. On non-Rockchip platforms, or platforms whose drivers do not expose `phy_registers`, use the `phytool` utility on GitHub for live register modification:
> [phytool-master-20240411134852-6i14wxp.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2025/zip/40395721/1738891734925-96b594ee-1734-4f08-abb1-a5045d6c61de.zip)
