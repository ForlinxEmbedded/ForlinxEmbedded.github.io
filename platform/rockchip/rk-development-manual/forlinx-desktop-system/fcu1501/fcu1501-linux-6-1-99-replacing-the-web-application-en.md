# FCU1501 Linux 6.1.99 Replacing the Web Application

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.


## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 2026/11/27 | V1.0 | Initial release |

## Common to Buildroot and Ubuntu 22.04 Systems
---

## 1. Background
The FCU1501 device includes an internal web application that helps customers monitor data and provides many features to simplify device usage. Because this was the initial design, some issues exist, so the web application version has been upgraded. This document describes the known issues in the web application and how to replace it; you can check whether the problems you encounter are caused by an outdated web application version.

**PS: If you encounter problems with the web application, it is recommended to replace it with the new version following this document first**

‍

## 2. Known Issues
1. Wi-Fi UI issue and `stop` script issue: the custom configuration in the Wi-Fi configuration interface **does not work properly**.
2. `/web/shell/stop.sh` has a problem and **cannot stop the web application properly**. The `stop` script is used to stop the web application.
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu1501/fcu1501-linux-6-1-99-replacing-the-web-application-en/d27_img001.png)
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu1501/fcu1501-linux-6-1-99-replacing-the-web-application-en/d27_img002.png)
3. 4G UI issue: when testing 4G dial-up in the Web application, dial-up may fail — the 4G information page shows no data, and the 4G and Wi-Fi services start automatically when the application launches. This is caused by incorrect internal file configuration. In the abnormal state, no 4G-related information appears in the red box. Sometimes "Auto Connect" for 4G / Wi-Fi is enabled by default.
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu1501/fcu1501-linux-6-1-99-replacing-the-web-application-en/d27_img003.png)
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu1501/fcu1501-linux-6-1-99-replacing-the-web-application-en/d27_img004.png)

‍

## 3. Upgrading the Web Application
All the issues above can be resolved by upgrading the web application, as follows:

New version of the web application:

1. Place the new web application in the `userdata` directory of the device file system
2. Extract it in the `userdata` directory to replace the original `web` folder
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu1501/fcu1501-linux-6-1-99-replacing-the-web-application-en/d27_img005.png)
3. Edit `/etc/wiet/daemon_4g.conf` and change `log_path` to `/run/daemon_4g/`
4. Reboot the FCU1501 device after completing the steps above

‍
