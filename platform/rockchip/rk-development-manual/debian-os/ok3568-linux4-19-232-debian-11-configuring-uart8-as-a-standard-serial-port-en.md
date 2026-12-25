# OK3568 Linux 4.19.232 Debian 11 Configuring UART8 as a Standard Serial Port (Alternate)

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

Alternate edition of the OK3568 Linux 4.19.232 Debian 11 guide to converting Bluetooth module UART8 into a standard serial port.

## Procedure
The Bluetooth and Wi-Fi initialization scripts in this file occupy `ttyS8`. Remove the executable permission from the Wi-Fi/Bluetooth scripts and run the following command:

```plain
chmod -x /etc/init.d/rkbt.sh
chmod -x /etc/init.d/rkwifibt.sh
```

Run `sync` to flush the changes, then run `reboot` to restart the development board.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/debian-os/ok3568-4-19-232-debian-11-configuring-uart8-as-a-standard-serial-port-en/d04_img001.png)
