# OK3576 6.1.84 Forlinx Desktop 24.04 Disabling Automatic Screen Blank

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 04/11/2025 | V1.0 | Initial release |


## Overview

Disable automatic screen blanking on Forlinx Desktop 24.04.

> **Note:** Verified on OK3576-C Forlinx Desktop 24.04 User Documentation R2.

## 1. Background

The desktop blanks automatically. External events such as mouse, keyboard, or board button presses can wake it, but login is then required. Some customers find this inconvenient, so this document describes how to disable automatic screen blanking.

## 2. Desktop Method

Two settings need to be changed: **Power Manager** and **Xfce Screensaver**.

![Desktop settings menu](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3576/ok3576-6-1-84-forlinx-desktop-24-04-disabling-automatic-screen-blank-en/1762226777862_493f44ba_cd4b_4966_8551_d481268d3579.png)

Click the icon in the upper-left corner of the GUI: **Settings → Power Manager → Display**.

![Power Manager Display settings](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3576/ok3576-6-1-84-forlinx-desktop-24-04-disabling-automatic-screen-blank-en/1762226788826_40b873b6_9d8f_4645_8d9f_26c9a2744f02.png)

Click the icon in the upper-left corner: **Settings → Xfce Screensaver → Screensaver**, and uncheck **Enable Screensaver**.

![Uncheck Enable Screensaver](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3576/ok3576-6-1-84-forlinx-desktop-24-04-disabling-automatic-screen-blank-en/1762226805232_09b6de81_bae1_45e8_9771_8bb615a7820d.png)

Click **Settings → Xfce Screensaver → Lock Screen** and uncheck **Enable Lock Screen**.

![Uncheck Enable Lock Screen](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3576/ok3576-6-1-84-forlinx-desktop-24-04-disabling-automatic-screen-blank-en/1762226839935_a6ad3c9e_fb7f_407f_8b34_583ffbbcd16e.png)

## 3. Command-Line Method

1. Disable the Xfce screensaver completely by disabling its autostart entry:

```text
mv /etc/xdg/autostart/xfce4-screensaver.desktop /etc/xdg/autostart/xfce4-screensaver.desktop.bak
```text
2. Disable automatic suspend:

```text
xset s off
xset -dpms
```text
Check the result:

```text
xset q | grep "DPMS is"
```text
If the output shows `Disabled`, the configuration succeeded.
