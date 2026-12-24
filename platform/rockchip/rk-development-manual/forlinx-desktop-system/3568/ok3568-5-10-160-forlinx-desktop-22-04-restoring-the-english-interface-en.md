# OK3568 5.10.160 Forlinx Desktop 22.04 Restoring the English Interface

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 03/07/2025 | V1.0 | Initial release |


## Overview

Tested on OK3568 Forlinx Desktop 22.04 R1.

## 1. Background

Ubuntu 22.04 adds Chinese language support by default. Some customer products are shipped abroad and need a fully English interface.

## 2. Procedure

```text
# Log in as root (user: root, password: root)
root@ok3568:~# rm /etc/profile.d/zh_CN.sh
root@ok3568:~# apt remove language-pack-zh-hans
root@ok3568:~# locale-gen en_US
root@ok3568:~# vi /etc/default/locale
# Change to the following
LANG=en_US
LC_ALL=en_US
LANGUAGE=en_US
root@ok3568:~# sync
root@ok3568:~# reboot
```text
## 3. Result

![English desktop interface](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-restoring-the-english-interface-en/1751523487698_96f46890_1212_4650_88de_c02b30a1b650.png)
