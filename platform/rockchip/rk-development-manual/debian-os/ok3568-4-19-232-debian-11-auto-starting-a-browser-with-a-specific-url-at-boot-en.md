# OK3568 4.19.232 Debian 11 Auto-Starting a Browser with a Specific URL at Boot

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.


## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 2025/02/24 | V1.0 | Initial release |

## Overview

This method has only been tested and verified on OK3568 Debian 11. It automatically launches a browser and opens a specific URL at boot.

## Requirements
+ Applies to scenarios where a browser must be launched automatically at boot to open a specified URL.

## 1. Enter the Configuration File Directory
```shell
root@ok3568：# cd /home/linaro/.config
root@ok3568：/home/linaro/.config# mkdir autostart&&cd autostart
```

## 2. Edit the Contents of `my.desktop`
```shell
root@ok3568：/home/linaro/.config/autostart#  vi my.desktop
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/debian-os/ok3568-4-19-232-debian-11-auto-starting-a-browser-with-a-specific-url-at-boot-en/d05_img001.png)

## 3. Set Permissions on the `autostart` Folder
```shell
root@ok3568：/home/linaro/.config# chmod 777 autostart/
```

## 4. Run `sync` and Reboot the Development Board
```shell
root@ok3568：/home/linaro/.config# sync
root@ok3568：/home/linaro/.config# reboot
```
