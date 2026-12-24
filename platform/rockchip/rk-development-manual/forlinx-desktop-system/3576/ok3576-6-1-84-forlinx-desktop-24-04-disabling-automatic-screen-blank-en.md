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

![Desktop settings menu](https://cdn.nlark.com/yuque/0/2025/png/45535139/1762226777862-493f44ba-cd4b-4966-8551-d481268d3579.png)

Click the icon in the upper-left corner of the GUI: **Settings → Power Manager → Display**.

![Power Manager Display settings](https://cdn.nlark.com/yuque/0/2025/png/45535139/1762226788826-40b873b6-9d8f-4645-8d9f-26c9a2744f02.png)

Click the icon in the upper-left corner: **Settings → Xfce Screensaver → Screensaver**, and uncheck **Enable Screensaver**.

![Uncheck Enable Screensaver](https://cdn.nlark.com/yuque/0/2025/png/45535139/1762226805232-09b6de81-bae1-45e8-9771-8bb615a7820d.png)

Click **Settings → Xfce Screensaver → Lock Screen** and uncheck **Enable Lock Screen**.

![Uncheck Enable Lock Screen](https://cdn.nlark.com/yuque/0/2025/png/45535139/1762226839935-a6ad3c9e-fb7f-407f-8b34-583ffbbcd16e.png)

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
