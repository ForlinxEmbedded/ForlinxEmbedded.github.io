# OK3568 4.19.206 Forlinx Desktop 20.04 Auto-Starting Applications at Boot

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 05/09/2024 | V1.0 | Initial release |


## 1. Overview

This document uses a `.desktop` launcher under `/etc/xdg/autostart` to start an application automatically at boot, using the preinstalled Chromium browser as an example.

## 2. Procedure

Create an autostart file named `autostart-chromium.desktop`. Any file name is allowed, but the extension must be `.desktop`:

```text
root@ok3568:~# vi /etc/xdg/autostart/autostart-chromium.desktop
```text
Add the following content:

```text
[Desktop Entry]      # Required; identifies this as a Desktop Entry file
Version=1.0          # Optional; version number
Name=chromium        # Required; application name
Exec=/bin/chromium   # Required; full absolute path to the application
StartupNotify=false  # Optional; boolean startup notification
Type=Application     # Required; entry type
```text
![Autostart desktop file](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-auto-starting-applications-at-boot-en/1725354621585_31b5706c_bd34_46a1_9fa4_7bb5156f7b59.webp)

Save and exit, then reboot the development board to verify that the application starts automatically.

For other keywords in Linux `.desktop` launcher files, refer to online documentation.
