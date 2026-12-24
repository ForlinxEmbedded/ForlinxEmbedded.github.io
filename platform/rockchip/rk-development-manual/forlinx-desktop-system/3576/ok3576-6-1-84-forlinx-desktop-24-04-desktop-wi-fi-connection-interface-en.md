# OK3576 6.1.84 Forlinx Desktop 24.04 Desktop Wi-Fi Connection Interface

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/09/2025 | V1.0 | Initial release |


## Overview

Introduction to the desktop Wi-Fi connection interface on OK3576 6.1.84 Forlinx Desktop 24.04.

## 1. Interface Overview

OK3576 provides three connectable interfaces by default, corresponding to three nodes created by the AW-CM358 module.

From top to bottom, the three interfaces use `wfd0`, `uap0`, and `wlan0`:

![Desktop Wi-Fi connection interfaces](https://cdn.nlark.com/yuque/0/2025/png/27963280/1758681261703-3cb668a3-d4bf-4f91-9b61-3efd5181a73b.png)

![Wi-Fi interface list](https://cdn.nlark.com/yuque/0/2025/png/27963280/1758681437238-d8eb7499-3aa4-481a-a19d-334fec28f273.png)

1. The first interface uses the `wfd0` node for Wi-Fi signals. It is generally used for P2P direct connection or wireless screen casting, not for internet access; connecting to a phone hotspot may fail negotiation.
2. `uap0` is the node used when the Wi-Fi module is configured in AP mode.
3. `wlan0` is the main Wi-Fi interface, normally used to connect to routers, phone hotspots, and so on.

## 2. Hide Interfaces from the Desktop

Edit `/etc/NetworkManager/conf.d/default-wifi-powersave-on.conf` and add the following at the end of the file:

```text
# Exclude a single interface
[keyfile]
unmanaged-devices=interface-name:wfd0

# Exclude multiple interfaces
unmanaged-devices=interface-name:wfd0;interface-name:uap0
```text
Result:

![Desktop Wi-Fi interface after hiding wfd0](https://cdn.nlark.com/yuque/0/2025/jpeg/27963280/1758685257781-dd13344c-5a49-4b1c-91ef-5181c8f9d339.jpeg)
