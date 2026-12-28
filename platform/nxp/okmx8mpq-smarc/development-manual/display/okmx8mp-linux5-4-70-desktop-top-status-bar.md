# OKMX8MP Linux 5.4.70 Showing the Desktop Top Status Bar

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

> **Note:** Verified on the OKMX8MP / OKMX8MX platform. Other platforms and systems may refer to it and make adjustments as needed.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 13/01/2025 | V1.0 | Initial Version |

## Overview

This document describes how to enable the Weston top status bar on the OKMX8MP Linux 5.4.70 system.

By default, the Weston top status bar showing the time is hidden. To enable it, follow the steps below. Power on the board and run the following command in the board terminal to open the Weston configuration file:

```plain
root@OK8MP:~# vi /etc/xdg/weston/weston.ini
```

Modify the file content as follows:

```plain
[shell]
panel-position=null
#size=1920x1080
background-image=/usr/share/weston/logo-1280x800.png
background-type=scale
```

Change it to:

```plain
[shell]
panel-position=top
#size=1920x1080
background-image=/usr/share/weston/logo-1280x800.png
background-type=scale
```

Run `sync` to save and reboot the development board; the status bar will now be shown on the Qt desktop.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/display/okmx8mp-linux5-4-70-desktop-top-status-bar/1719454911076_409c9144_65f3_4f34_a6b2_65805bc2402e.png)
