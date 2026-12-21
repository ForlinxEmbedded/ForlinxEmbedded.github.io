# OK3568 4.19.206 Buildroot Renaming a USB-to-Ethernet Adapter

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## USB-to-Ethernet Adapter Renaming Method

Create a new file named 99-com.rules in /etc/udev/rules.d and add the following content:

KERNELS=="1-1:1.0" corresponds to the USB port, which is displayed when the USB device is plugged in.

NAME="eth7" is the renamed Ethernet interface name.

**Note: Do not rename the network adapter to a name that has already been defined. For example, if the kernel has already recognized eth0, eth1, or eth2 during boot, avoid using these names again, as the renaming will fail.**

 You may rename the Ethernet interface to names like ethernet0, ethernet1, or ethernet2.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_USB_to_Ethernet_Adapter_Renaming_Method/1719646112945_d7012a4e_9957_4d38_8a60_65b59da56cbf.png)
