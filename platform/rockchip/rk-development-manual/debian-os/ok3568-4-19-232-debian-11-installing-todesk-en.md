# OK3568 4.19.232 Debian 11 Installing ToDesk

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.


## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/01/2025 | V1.0 | Initial release |

## Overview

How to Install ToDesk on Debian 11

## Requirements
For scenarios where a debug serial port is unavailable on the board and remote debugging is required.

## Procedure
### Start the development board and run `vi /etc/vsftpd.conf`
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/debian-os/ok3568-4-19-232-debian-11-installing-todesk-en/d02_img001.png)

### Remove the `#` before `write_enable=YES` to allow data transfer over FTP
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/debian-os/ok3568-4-19-232-debian-11-installing-todesk-en/d02_img002.png)

### Upload the `todesk_4.1.0_aarch64.zip` archive from the attachment to the development board
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/debian-os/ok3568-4-19-232-debian-11-installing-todesk-en/d02_img003.png)

### Extract it with `unzip todesk_4.1.0_aarch64.zip`
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/debian-os/ok3568-4-19-232-debian-11-installing-todesk-en/d02_img004.png)

### Install ToDesk with `dpkg -i todesk_4.1.0_aarch64.deb`
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/debian-os/ok3568-4-19-232-debian-11-installing-todesk-en/d02_img005.png)

### Launch with `todesk`; the login screen appears on the board, and after a successful login the following screen is displayed
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/debian-os/ok3568-4-19-232-debian-11-installing-todesk-en/d02_img006.png)

### Connect from a PC
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/debian-os/ok3568-4-19-232-debian-11-installing-todesk-en/d02_img007.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/debian-os/ok3568-4-19-232-debian-11-installing-todesk-en/d02_img008.png)


## Annex
[todesk_4.1.0_aarch64.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2025/zip/45576790/1737162829181-ce28c4fb-7cbc-48ed-bb30-a1cc08d62df1.zip)
