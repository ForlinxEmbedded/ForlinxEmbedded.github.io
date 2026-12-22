# OK3568 4.19.206 Buildroot Fixing the Name of a USB-to-Ethernet or Serial Adapter (udev)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 22/12/2026 | V1.0 | Initial release |

# Fixing the Name of a USB-to-Ethernet or Serial Adapter
1. Use the command to view the rules

udevadm info --attribute-walk --path=$(udevadm info --query=path --path=/sys/class/net/eth0) 

udevadm info --attribute-walk --path=$(udevadm info --query=path --name=<font style="color:#FF0000;">/dev/ttyUSB0</font>) 

udevadm info --attribute-walk --path=$(udevadm info --query=path --name=<font style="color:#FF0000;">/dev/ttyXRUSB0</font>) 

udevadm info --attribute-walk --path=$(udevadm info --query=path --name=<font style="color:#FF0000;">/dev/usb-serial1</font>) 


![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/usb/ok3568-4-19-206-buildroot-fixing-the-name-of-a-usb-to-ethernet-or-serial-adapter-udev-en/1719646905604_a945622e_3f7f_438b_9130_9d74877cefea.png)


2. Select a few rules from the above figure:

Create/etc/udev/rules.d/99rename.rules files

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/usb/ok3568-4-19-206-buildroot-fixing-the-name-of-a-usb-to-ethernet-or-serial-adapter-udev-en/1719646905795_ff261798_5d26_4e4f_b3eb_4e311498862c.png)


3. Add executable permissions

chmod +x /etc/udev/rules.d/99rename.rules


4. Restart the development board and test that the serial port on the USB interface has been fixed.The user application can directly use/dev/usb-serial-1 to call the serial port on the relevant USB interface.
