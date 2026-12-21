# OK3568 5.10.160 Buildroot Changing the Wallpaper (Default Earth Image)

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
This document describes how to replace the desktop background image by editing the configuration file. The image discussed here is the Earth image displayed after the Forlinx logo during startup.

## 2. Modifying the Image

### On the Board
The desktop background is defined in `/etc/xdg/weston/weston.ini.d/02-desktop.ini`:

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

### In the Source Code
![Wallpaper source path](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-changing-the-wallpaper-default-earth-image-en/1770170062259_7627c912_ab79_4273_8b4d_965dda0ed4c3.png)

Place the replacement image in the directory shown above and rename it to `2-1280x800`. The image must be in **PNG** format.
