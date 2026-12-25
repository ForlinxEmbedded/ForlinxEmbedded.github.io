# OK3588 5.10.209 Forlinx Desktop 22.04 Adding a Desktop Shortcut to Launch an Application

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.


## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 29/05/2025 | V1.0 | Initial release |

## Overview

This document describes how to add a desktop icon on the OK3588 Desktop 22.04 system and click it to launch an application.

## Introduction
This document describes how to add a desktop icon on the OK3588 Desktop 22.04 system and click it to launch an application, using a Python application as an example.

## Procedure
1. Create `robot-arm.desktop` in `/home/forlinx/Desktop`:

```text
[Desktop Entry]
Name=robot-arm
Exec=python3 /home/forlinx/demo/dofbot_color_follow/color_follow2.py
Terminal=false
Type=Application
Icon=/home/forlinx/robot-icon.png
Categories=Education.Science
```

`Exec`: the command to execute

`Icon`: the icon path, specified as an absolute path

After adding the file as above, the icon appears on the desktop.

2. Modify Permissions

Right-click the desktop icon and select "Allow Launching":

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-209-forlinx-desktop-22-04-adding-a-desktop-shortcut-to-launch-an-application-en/d22_img001.png)

3. Double-click the icon to launch the application
