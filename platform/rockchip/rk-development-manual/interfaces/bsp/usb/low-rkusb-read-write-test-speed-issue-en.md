# Low RKUSB Read/Write Test Speed Issue

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 21/08/2024 | V1.0 | Initial release |

Regarding USB 3.0 read/write speed on Rockchip platforms and the associated USB camera limitations:

Rockchip documentation: docs\Common\USB\Rockchip_Developer_Guide_Linux_USB_Performance_Analysis_CN.pdf

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/usb/low-rkusb-read-write-test-speed-issue-en/1719741391996_63340762_1903_4c08_8f41_7495bce9e80d.png)


Theoretical 5 Gbps = 5000 Mbps = 625 MB/s

Devices supporting UAS: 350 MBps = 350 MB/s (70% of theoretical speed)

Devices not supporting UAS: 100 MBps = 100 MB/s (about 1/6 of theoretical speed)


Corresponding USB 3.0 UVC camera frame rate limitation due to USB host constraints

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/usb/low-rkusb-read-write-test-speed-issue-en/1719741405659_e517469a_5774_4591_a2cb_7dd9e065f197.png)
