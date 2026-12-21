# OK3568 5.10.160 Buildroot Changing the Wallpaper

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 09/09/2024 | V1.0 | Initial release |

## 1. Overview
This document describes how to replace the desktop background image by editing the configuration file. The image discussed here is the image displayed after the Forlinx logo during startup.

## 2. Modification Method
The desktop background is defined in the following file:

```text
root@OK3568-buildroot:~# cd /etc/xdg/weston/weston.ini.d/
root@OK3568-buildroot:/etc/xdg/weston/weston.ini.d# vi 02-desktop.ini
```

Replace the path in the highlighted line with the path to your own background image:

```text
[shell]
background-image=/usr/share/weston/test.png
background-type=scale
panel-position=none
locking=true
```
