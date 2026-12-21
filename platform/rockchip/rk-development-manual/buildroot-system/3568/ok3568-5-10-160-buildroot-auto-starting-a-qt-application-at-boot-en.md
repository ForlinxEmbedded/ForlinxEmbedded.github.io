# OK3568 5.10.160 Buildroot Auto-Starting a Qt Application at Boot

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 21/10/2024 | V1.0 | Initial release |

## 1. Overview
This document uses the camera Qt application included with the development board as an example to describe how to start an application automatically at boot.

## 2. Modification Method

```text
root@OK3568-buildroot:~# vi /etc/init.d/S99matrix-browser
```

Add the absolute path of the application to be auto-started in the highlighted area. The crossed-out entries are related to the desktop environment and must be commented out; otherwise, the desktop environment will replace the auto-started application.

![Auto-start configuration](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-auto-starting-a-qt-application-at-boot-en/1729492624149_5ad9c529_070c_447e_8391_87bdfffbec86.png)
