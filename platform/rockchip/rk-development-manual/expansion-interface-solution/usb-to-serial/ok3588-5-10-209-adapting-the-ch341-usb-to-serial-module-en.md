# OK3588 5.10.209 Adapting the CH341 USB-to-Serial Module

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Disclaimer
The copyright of this manual is owned by Forlinx Embedded Technology Co., Ltd. Without the written permission of the Company, no entity or individual has the right to copy, distribute, or reproduce any part of this manual in any form. Violators will be held legally liable.

All services provided by Forlinx Embedded Co., Ltd. are intended to assist users in accelerating the development of their products. Any programs, documents, test results, solutions, support, and other materials and information provided during the service process are for reference only. Users have the right not to use them or to modify them for their own reference. The company does not provide any guarantees regarding completeness, reliability, etc. The company shall not be held liable for any special, incidental, or indirect losses incurred by users during their use for any reason.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 2026/01/05 | V1.0 | Initial release |

## Overview

This document describes how to adapt the CH341 driver on Linux 5.10.209 to support USB-to-serial functionality. The method is similar for other platforms or systems and can be used as a reference.

## 1. Add the Configuration
Run `./build.sh kconfig` in the source root directory to open the configuration interface.

```shell
./build.sh kconfig
```

Press `/` and search for `CONFIG_USB_SERIAL_CH341`; by default the CH341 driver is not configured.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/usb-to-serial/ok3588-5-10-209-adapting-the-ch341-usb-to-serial-module-en/d24_img001.png)

Press `1` to enter the configuration option and enable "USB Winchiphead CH341 Single Port Serial Driver".

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/usb-to-serial/ok3588-5-10-209-adapting-the-ch341-usb-to-serial-module-en/d24_img002.png)

Save and exit.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/usb-to-serial/ok3588-5-10-209-adapting-the-ch341-usb-to-serial-module-en/d24_img003.png)


## 2. Build and Flash
Rebuild the kernel and flash it to the development board.

## 3. Testing
After boot, run the following command to check whether the configuration took effect; `=y` indicates success.

```shell
 zcat /proc/config.gz | grep CONFIG_USB_SERIAL_CH341
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/usb-to-serial/ok3588-5-10-209-adapting-the-ch341-usb-to-serial-module-en/d24_img004.png)

Raise the print level to the maximum to make it easier to view debug messages when plugging in the module.

```shell
root@ok3588:~# echo 7 > /proc/sys/kernel/printk
```

After plugging in the module, it is recognized and `ttyUSB0` is created, but the connection is then dropped.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/usb-to-serial/ok3588-5-10-209-adapting-the-ch341-usb-to-serial-module-en/d24_img005.png)

From the log, this is caused by the BRLTTY service. `brltty` is a Linux background service that provides Braille display support for visually impaired users, so this service must be disabled or removed.

```shell
apt apt remove --purge brltty
```
