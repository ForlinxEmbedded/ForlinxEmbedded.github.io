# OKMX9352 Linux 6.1.36 Screen Rotation

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Linux 6.1.36 operating system on the Forlinx OKMX93xx series platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Overview

This document describes how to rotate the display on the OKMX93xx series development board.

## Modification Method

1. Check the display name:

```plain
root@ok-mx93:~# ls /sys/class/drm/
card0 card0-LVDS-1 version
```

2. Modify `/etc/xdg/weston/weston.ini` and add the following content:

```plain
root@ok-mx93:~# vi /etc/xdg/weston/weston.ini
......
[output]
name=LVDS-1
mode=1280x800@60
transform=rotate-90
... ...
```

Run `sync` to save and then reboot; the screen will be rotated.
