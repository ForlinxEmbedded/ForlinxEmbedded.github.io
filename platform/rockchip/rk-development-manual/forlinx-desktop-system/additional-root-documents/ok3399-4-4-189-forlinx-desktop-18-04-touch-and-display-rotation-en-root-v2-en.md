# OK3399 4.4.189 Forlinx Desktop 18.04 Touch and Display Rotation (Alternate)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.


## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 25/08/2025 | V1.0 | Initial release |

## Overview

This document describes how to rotate the touch input and display on the OK3399 4.4.189 Forlinx Desktop 18.04 platform.

Note: Log in to the debug serial port as the `forlinx` user.

## 1. Display Rotation
The standard method uses the `xrandr` command.

Rotate 90° counterclockwise (left)

```shell
xrandr --output DSI-1 --rotate left
```

Rotate 90° clockwise (right)

```shell
xrandr --output DSI-1 --rotate right
```

Rotate 180°

```shell
xrandr --output DSI-1 --rotate inverted
```

Restore to normal

```shell
xrandr --output DSI-1 --rotate normal
```

Automatic Rotation at Boot
Run `sudo vi /etc/X11/Xsession.d/55gnome-session_gnomerc` on the board
After opening the file, add `xrandr --output DSI-1 --rotate left` on the last line
Save, run `sync`, and reboot

## 2. Touch Rotation
Touch input is managed by `libinput`; the configuration file is located at:

/usr/share/X11/xorg.conf.d/40-libinput.conf

To configure touch rotation with `libinput`, create the following path on the board:

/etc/X11/xorg.conf.d/

Copy the `40-libinput.conf` file there

Open the file, locate the "libinput touchscreen catchall" section, and add the following content:
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3399/ok3399-4-4-189-forlinx-desktop-18-04-touch-and-display-rotation-en-root-v2-en/d06_img001.png)

The `evtest` command:
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3399/ok3399-4-4-189-forlinx-desktop-18-04-touch-and-display-rotation-en-root-v2-en/d06_img002.png)

Use the corresponding event number from the `evtest` output

The nine numbers in the command form a 3×3 transformation matrix
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3399/ok3399-4-4-189-forlinx-desktop-18-04-touch-and-display-rotation-en-root-v2-en/d06_img003.png)

For the desired rotation angle, write the corresponding matrix in row-vector form into the configuration file
