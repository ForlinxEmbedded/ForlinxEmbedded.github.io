# OK3399 4.4.189 Forlinx Desktop 18.04 Changing the desktop environment

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 25/08/2025 | V1.0 | Initial release |


## Overview

This document describes how to change the desktop environment on OK3399 4.4.189 Forlinx Desktop 18.04, using the Xfce desktop as an example. Make sure the development board is connected to the network.

All steps below are performed on the development board:

1. Change the software repository:

```text
forlinx@forlinx:~$ sudo vi /etc/apt/sources.list
[sudo] password for forlinx:   # Enter the password; no characters are echoed
```
For repository URLs, search for a Linux arm64 mirror.

2. Install Xfce:

```text
forlinx@forlinx:~$ sudo apt-get update
forlinx@forlinx:~$ sudo apt-get upgrade
forlinx@forlinx:~$ sudo apt-get install xfce4
```
Wait for the installation to finish, then configure Xfce as the default desktop environment.

1. Log out:

![Log out](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3399/ok3399-4-4-189-forlinx-desktop-18-04-changing-the-desktop-environment-en-root-en/1724466015371_43619ba3_368f_4b1b_8102_45ccecd42967.png)

![Logout menu](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3399/ok3399-4-4-189-forlinx-desktop-18-04-changing-the-desktop-environment-en-root-en/1724466038376_7ea96f95_391c_4880_9f32_736527763e1f.png)

2. Select the default desktop environment and log back in:

![Selecting Xfce session](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3399/ok3399-4-4-189-forlinx-desktop-18-04-changing-the-desktop-environment-en-root-en/1724466091261_99ceaeaf_2091_48b9_b75e_1f82b4cd02cf.png)

3. After entering the new desktop environment, select the default configuration to get the status bar (optional).

> **Note:** If you encounter lag or display glitches during the process, reboot the development board.

![Xfce desktop](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3399/ok3399-4-4-189-forlinx-desktop-18-04-changing-the-desktop-environment-en-root-en/1724466170085_d6b9977e_aa62_4dd4_8927_cb201fa5cc48.png)

After the settings are complete, reboot to verify:

```text
forlinx@forlinx:~$ sync
forlinx@forlinx:~$ sudo reboot
```
To package the result into an image, refer to:

- Image packaging: [http://bbs.witech.com.cn/article-751-1.html](http://bbs.witech.com.cn/article-751-1.html)
- Expanding `ubuntu.img`: [3399 Ubuntu file system modification in a PC VM (QEMU) - witech.com.cn](http://bbs.witech.com.cn/article-605-1.html)
