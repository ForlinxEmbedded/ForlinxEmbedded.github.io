# OK3568 5.10.160 Forlinx Desktop 22.04 Setting a Static IP on eth0

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/12/2026 | V1.0 | Initial release |


## Overview

This document describes how to set a static IP for `eth0` on the OK3568-C development board.

## Scope

This document applies primarily to the Forlinx OK3568-C platform running Forlinx Desktop 22.04. Other platforms may use it as a reference, but differences exist and customers should adapt the steps to their own systems.

## Procedure

Edit the following configuration file:

```text
sudo vim /etc/netplan/01-netcfg.yaml
```text
![Netplan configuration file](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-setting-a-static-ip-on-eth0-en/1774344636448_b2a08518_444f_47db_a354_08c0bc856510.png)

Change the IP address to your own address.

1. Save and exit the file, then apply and activate the configuration:

```text
sudo netplan apply
```text
Ping the network, then unplug and reconnect the Ethernet cable and check the interface with `ifconfig`. The IP address will remain unchanged.

![Static IP verification](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-setting-a-static-ip-on-eth0-en/1774344652490_ab69c0c8_7c15_4723_bf8f_73f7cb0b1176.png)
