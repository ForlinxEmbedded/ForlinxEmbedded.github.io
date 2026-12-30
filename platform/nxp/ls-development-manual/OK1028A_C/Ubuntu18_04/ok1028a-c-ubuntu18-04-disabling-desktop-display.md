# OK1028A-C Ubuntu 18.04 Disabling Desktop Display

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the OK1028A-C platform running Ubuntu 18.04. Other platforms may also reference it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

The demo interface on the 1028 board is implemented through the `marix.service` service. Check the status of the `marix.service` service.

```text

root@forlinx:~# systemctl status matrix.service
● matrix.service - matrix-browser
Loaded: loaded (/lib/systemd/system/matrix.service; enabled; vendor preset: enabled)
Active: active (running) since Thu 2022-06-09 14:59:37 CST; 6min ago
Main PID: 505 (matrix-browser.)
Tasks: 9 (limit: 1978)
CGroup: /system.slice/matrix.service
├─505 /bin/bash /usr/bin/matrix-browser.sh
└─515 /usr/bin/matrix-browser 127.0.0.1

Jun 09 14:59:37 forlinx systemd[1]: Started matrix-browser.
Jun 09 14:59:38 forlinx matrix-browser.sh[505]: libpng warning: iCCP: known incorrect sRGB profile
Jun 09 14:59:38 forlinx matrix-browser.sh[505]: libpng warning: iCCP: known incorrect sRGB profile
Jun 09 14:59:39 forlinx matrix-browser.sh[505]: Using Wayland-EGL
Jun 09 14:59:39 forlinx matrix-browser.sh[505]: Using the 'xdg-shell-v6' shell integration

```

Stopping the `matrix.service` service disables the desktop display.

Temporarily disable and check the result

```text

root@forlinx:~# systemctl  stop matrix.service  //stop the service
root@forlinx:~# systemctl restart matrix.service  //restart the service

```

Permanently disable the display

```text

root@forlinx:~# systemctl  disable matrix.service  //disable the service at boot
Removed /etc/systemd/system/multi-user.target.wants/matrix.service.

```

Permanently enable the display

```text

root@forlinx:~# systemctl enable matrix.service  //enable the service at boot
Created symlink /etc/systemd/system/multi-user.target.wants/matrix.service → /lib/systemd/system/matrix.service.

```
