# OK3568 4.19.206 Buildroot Renaming a USB-to-Ethernet Adapter (udev)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 22/12/2026 | V1.0 | Initial release |

# Renaming a USB-to-Ethernet Adapter
Create a new file named 99-com.rules in /etc/udev/rules.d and add the following content:

KERNELS=="1-1:1.0" corresponds to the USB port, which is displayed when the USB device is plugged in.

NAME="eth7" is the renamed Ethernet interface name.

<font style="color:#FF0000;">Note:</font>

<font style="color:#FF0000;">Do not rename a network interface to a name that is already in use. For example, eth0 is already recognized by the kernel at boot.</font>

<font style="color:#FF0000;">Do not use eth1 or eth2 either, as renaming to any of these three names will fail. You may name the Ethernet interfaces ethernet0, ethernet1, and ethernet2 instead.</font>

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/usb/ok3568-4-19-206-buildroot-renaming-a-usb-to-ethernet-adapter-udev-en/1719646112945_d7012a4e_9957_4d38_8a60_65b59da56cbf.png)
