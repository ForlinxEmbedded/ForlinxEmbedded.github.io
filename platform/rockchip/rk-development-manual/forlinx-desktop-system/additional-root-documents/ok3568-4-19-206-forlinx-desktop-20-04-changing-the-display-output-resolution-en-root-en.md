# OK3568 4.19.206 Forlinx Desktop 20.04 Changing the Display Output Resolution

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/09/2024 | V1.0 | Initial release |


## Overview

Set the display output resolution from the command line in a terminal on an Ubuntu development board.

## 1. Introduction

Open a terminal on the Ubuntu development board to configure the screen resolution from the command line.

## 2. Procedure

The development board needs a display (select the correct screen), a mouse, and a keyboard connected. Right-click on the desktop and select **Terminal emulator** to open a terminal.

![Opening the terminal emulator](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-changing-the-display-output-resolution-en-root-en/1738913679721_d94ee597_0244_413e_a6fa_365fa0372a2d.jpeg)

```text
forlinx@ok3568:~$ xrandr                    # Show current display information
Screen 0: minimum 320 x 200, current 1024 x 600, maximum 8192 x 8192
DSI-1 connected primary 1024x600+0+0 (normal left inverted right x axis y axis) 0mm x 0mm
   1024x600      56.06*+                    # Current resolution
forlinx@ok3568:~$ cvt 900 500               # Example: set 900x500 resolution
# 904x500 59.56 Hz (CVT) hsync: 31.03 kHz; pclk: 35.00 MHz
Modeline "904x500_60.00"   35.00  904 928 1016 1128  500 503 513 521 -hsync +vsync
forlinx@ok3568:~$ xrandr --newmode "900x500" 35.00  904 928 1016 1128  500 503 513 521 -hsync +vsync   # Add new output mode using the modeline above
forlinx@ok3568:~$ xrandr --addmode DSI-1 "900x500"     # Add the new mode to the display
forlinx@ok3568:~$ xrandr            # Confirm the mode was added
Screen 0: minimum 320 x 200, current 1024 x 600, maximum 8192 x 8192
DSI-1 connected primary 1024x600+0+0 (normal left inverted right x axis y axis) 0mm x 0mm
   1024x600      56.06*+
   900x500       59.56                      # Newly added
forlinx@ok3568:~$ xrandr --output DSI-1 --mode 900x500  # Switch to the new resolution
forlinx@ok3568:~$ xrandr
Screen 0: minimum 320 x 200, current 1024 x 600, maximum 8192 x 8192
DSI-1 connected primary 904x500+0+0 (normal left inverted right x axis y axis) 0mm x 0mm
   1024x600      56.06 +
   900x500       59.56*                     # Current resolution
```
![Display resolution changed](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-changing-the-display-output-resolution-en-root-en/1738914685720_a6bee82b_10b8_48ae_accd_6a59bc541aa5.jpeg)
