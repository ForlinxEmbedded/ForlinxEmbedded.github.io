# Low USB Read/Write Test Throughput on the RK Platform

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

This document explains USB 3.0 read/write speed on Rockchip platforms and the associated USB camera limitations.

Reference: Rockchip documentation `docs/Common/USB/Rockchip_Developer_Guide_Linux_USB_Performance_Analysis_CN.pdf`.

![Rockchip USB performance analysis](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/peripheral-interface-adaptation/bsp/usb/low-usb-read-write-test-throughput-on-the-rk-platform-en/1719741391996_63340762_1903_4c08_8f41_7495bce9e80d.png)

Theoretical USB 3.0 bandwidth: 5 Gbps = 5000 Mbps = 625 MB/s.

- Devices supporting UAS: 350 MB/s (about 7/10 of the theoretical maximum).
- Devices not supporting UAS: 100 MB/s (about 1/6 of the theoretical maximum).

Due to USB host limitations, USB 3.0 UVC camera frame rate is also constrained:

![USB 3.0 UVC camera frame rate limits](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/peripheral-interface-adaptation/bsp/usb/low-usb-read-write-test-throughput-on-the-rk-platform-en/1719741405659_e517469a_5774_4591_a2cb_7dd9e065f197.png)
