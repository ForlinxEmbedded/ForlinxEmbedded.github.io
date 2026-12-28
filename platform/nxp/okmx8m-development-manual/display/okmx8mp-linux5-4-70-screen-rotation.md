# OKMX8MP Linux 5.4.70 Screen Rotation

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

This document describes how to rotate the desktop display by modifying the Weston configuration on the OKMX8MP Linux 5.4.70 system. The boot logo is not rotated and must be pre-rotated to match the display orientation.

## 1.1 Modifying the Weston Configuration for Rotation

1. Check the current display output node:

```plain
root@OK8MP:~# ls /sys/class/drm/
card0  card1  card1-DSI-1  card1-HDMI-A-1  card1-LVDS-1  renderD128  version
```

```plain

```

2. Open the configuration file `weston.ini`:

```plain
root@OK8MP:~# vi /etc/xdg/weston/weston.ini
```

3. Add the following configuration to `weston.ini`:
+ Rotate MIPI by 180 degrees:

```plain
[output]
name=DSI-1
mode=1024x600@60
transform=rotate-180
```

+ Rotate LVDS by 90 degrees:

```plain
[output]
name=LVDS-1
mode=1280x800@60
transform=rotate-90
```

## 1.2 Rotation Result

After following the steps above, the result is as shown:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/display/okmx8mp-linux5-4-70-screen-rotation/1719453676596_9b6dbbbc_8553_4163_b241_b2d0f9678c04.jpeg)
