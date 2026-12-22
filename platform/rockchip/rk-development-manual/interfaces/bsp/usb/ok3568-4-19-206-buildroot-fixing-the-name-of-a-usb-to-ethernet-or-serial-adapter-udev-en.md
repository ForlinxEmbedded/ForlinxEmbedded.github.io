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


![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719646905604-a945622e-3f7f-438b-9130-9d74877cefea.png)


2. Select a few rules from the above figure:

Create/etc/udev/rules.d/99rename.rules files

![Image](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719646905795-ff261798-5d26-4e4f-b3eb-4e311498862c.png)


3. Add executable permissions

chmod +x /etc/udev/rules.d/99rename.rules


4. Restart the development board and test that the serial port on the USB interface has been fixed.The user application can directly use/dev/usb-serial-1 to call the serial port on the relevant USB interface.
