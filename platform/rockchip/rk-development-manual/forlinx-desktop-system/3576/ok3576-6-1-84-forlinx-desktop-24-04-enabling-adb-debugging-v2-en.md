# OK3576 6.1.84 Forlinx Desktop 24.04 Enabling ADB Debugging (Ubuntu Image)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 07/05/2025 | V1.1 | Initial release |

## Overview

Enable ADB debugging on the Ubuntu system. **Note: verified on the Ubuntu 24.04 R1 image.**

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 01/04/2025 | V1.0 | Initial release |
| 07/05/2025 | V1.1 | Updated |

## Requirement

OK3576 Ubuntu 24.04 does not support ADB debugging by default.

## 1. Modification Method

1. Download the attached `adbd.tar` archive and copy it to the root directory of the development board via USB drive or `scp`.
2. Extract `adbd.tar` in the root directory:

```bash
root@localhost:/# tar xvf adbd.tar
usr/
usr/bin/
usr/bin/usbdevice
usr/bin/adbd
```

3. Run `sync` to save changes, then reboot the board.

## 2. Verification Method

1. Confirm that the `adbd` service is running on the board:

```bash
root@localhost:/# ps -ef | grep adbd
root         971     969  0 03:52 ?        00:00:00 /usr/bin/adbd
root        2395    2367  0 03:56 ttyFIQ0  00:00:00 grep --color=auto adbd
```

2. Perform ADB debugging from the PC:
   - Install the ADB debugging tool on the PC.
   - Connect the PC and the board's Type-C port with a USB 3.0 data cable, and open a command prompt on the PC.
   - Power on the board; the ADB device is detected and ADB debugging works.

PC side:

![ADB device detected on PC](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3576/ok3576-6-1-84-forlinx-desktop-24-04-enabling-adb-debugging-v2-en/pc_adb.png)

Board side:

![ADB debugging on the board](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3576/ok3576-6-1-84-forlinx-desktop-24-04-enabling-adb-debugging-v2-en/board_adb.png)

## 3. Attachment

[adbd.tar](https://forlinx-book.yuque.com/attachments/yuque/0/2025/tar/45471242/1746590219899-660e97f9-044d-4f15-ab1e-b72de5057a70.tar)
