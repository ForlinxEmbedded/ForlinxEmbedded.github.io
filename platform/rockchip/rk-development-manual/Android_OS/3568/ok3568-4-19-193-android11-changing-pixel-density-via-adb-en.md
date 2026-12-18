# OK3568 4.19.193 Android 11 Changing the Pixel Density via ADB

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 01/12/2023 | V1.0 | Initial release |

## Scope

This guide applies mainly to the OKT3568-C platform running the Android 11 operating system. Other platforms can also use it as a reference, but differences exist between platforms, so customers need to adapt the steps to their own use.

## Changing the Pixel Density via ADB

### 1. Installing the ADB Tool

You can install the ADB tool yourself; many installation methods are available online.

As long as the ADB tool can be used in a terminal, it is sufficient.

### 2. Connecting the Development Board and Making Changes

After installing the ADB tool, use a data cable to connect the Type-C port below the USB 3.0 port on the OK3568 development board to the PC.

On the PC, press Windows + R, enter `cmd`, and open a command prompt.

Enter the following commands in turn to change the screen density and then test the display.

- `adb devices` — connect the device
- `adb shell wm density 160` — change the screen display density to 160
- `adb shell wm density` — check the current screen display density

After making the changes, perform a display test.

![Display test result after density change](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-changing-pixel-density-via-adb-en/1719473981552_b880f4c6_0151_4f88_8d9d_dade4fbe08fe.png)
