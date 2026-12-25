# OK1126B-S 6.1.141 Buildroot Replacing the Forlinx Earth Wallpaper

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/09/2026 | V1.0 | Initial release |

## Overview

This article explains how to replace the default Forlinx Earth logo wallpaper. The configuration files of RK3568 and OK1126B are not interchangeable, so the RK3568 procedure cannot be applied directly to the OK1126B platform.

## 1. Modifying on the Board (Method 1)

Overwrite the original image:

Prepare a PNG image (1024x600 is recommended to match the display).

Transfer it to `/usr/share/weston/` on the board and rename it to `2-1280x800.png` to overwrite the original file.

Finally run `sync && reboot`.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/buildroot-system/1126b/ok1126b-s-6-1-141-buildroot-replacing-the-forlinx-earth-wallpaper-en/e15_06_img007.png)

## 2. Modifying on the Board (Method 2)

Edit the `/etc/xdg/weston/weston.ini` configuration file and replace the corresponding image with your own.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/buildroot-system/1126b/ok1126b-s-6-1-141-buildroot-replacing-the-forlinx-earth-wallpaper-en/e15_06_img008.png)

## 3. Modifying in the Source Code

File to modify: `OK1126B-linux-source/buildroot/board/rockchip/rv1126b/fs-overlay/etc/xdg/weston/weston.ini`

```ini
[shell]
# top(default)|bottom|left|right|none, none to disable panel
panel-position=none
background-image=/usr/share/weston/2-1280x800.png
background-type=centered
```

Replace the `background-image` path above with the path of your own image.
