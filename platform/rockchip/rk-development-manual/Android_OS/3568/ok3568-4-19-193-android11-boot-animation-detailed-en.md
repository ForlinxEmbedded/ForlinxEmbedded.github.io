# OK3568 4.19.193 Android 11 Boot Animation

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 29/05/2026 | V1.0 | Initial release |

## Overview

This guide describes how to add an Android boot animation.

Note: the Android system has both a boot animation and a boot logo. To change the boot logo, see [RK Series Development Boards - Changing the Boot Logo/Animation](https://forlinx-book.yuque.com/rh74yu/rkword/igxg6076tvxpgplc#A197y).

## 1. Animation File Introduction

### 1.1 partX Files

The Android boot animation is the `bootanimation.zip` file, which contains two parts: `partX` and `desc.txt`.

The `partX` (0-100) folders store images with the same resolution as the screen, named with increasing numbers.

⚠️ Note: the selected images need to have their bit depth set. Currently, testing with a high bit depth (32-bit) shows that the screen may remain blank after configuration. The default animation images use an 8-bit depth.
![partX folder](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-boot-animation-detailed-en/1731744315628_22335df6_4aed_407e_9f19_e26546529ecc.png)

### 1.2 desc.txt File

The `desc.txt` file configures how the images are played. Its content is as follows:

```bash
720 1280 7
p 0 0 part0

```

- `720` is the screen resolution width
- `1280` is the screen resolution height
- `7` means 7 images are played per second
- `p` means play
- the first number `0` means loop playback, `1` means play once
- the second number `0` means the delay time
- `Part0` is the folder that stores the images

**The third line is blank; without a blank line Android will not parse it. It is recommended to copy the code above into your file and then modify it.**

**The description of `desc.txt` in the SDK is as follows:**

```shell
## desc.txt format

The first line defines the general parameters of the animation:

    WIDTH HEIGHT FPS

  * **WIDTH:** animation width (pixels)
  * **HEIGHT:** animation height (pixels)
  * **FPS:** frames per second, e.g. 60

It is followed by a number of rows of the form:

    TYPE COUNT PAUSE PATH [#RGBHEX CLOCK]

  * **TYPE:** a single char indicating what type of animation segment this is:
      + `p` -- this part will play unless interrupted by the end of the boot
      + `c` -- this part will play to completion, no matter what
  * **COUNT:** how many times to play the animation, or 0 to loop forever until boot is complete
  * **PAUSE:** number of FRAMES to delay after this part ends
  * **PATH:** directory in which to find the frames for this part (e.g. `part0`)
  * **RGBHEX:** _(OPTIONAL)_ a background color, specified as `#RRGGBB`
  * **CLOCK:** _(OPTIONAL)_ the y-coordinate at which to draw the current time (for watches)

There is also a special TYPE, `$SYSTEM`, that loads `/system/media/bootanimation.zip`
and plays that.
```

## 2. Compressing the Folder into a bootanimation.zip File (Either Method Works)

### 2.1 Compression Method for Windows
![Compressing the folder](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-boot-animation-detailed-en/1731744315806_e4aabb61_f66f_4191_96a4_a9f19ca94375.png)

When compressing into `bootanimation.zip`, select both `part0` and `desc.txt` and right-click to create the ZIP file. Otherwise, an extra folder will be added after extraction. Double-click `bootanimation.zip` to make sure it contains only `part0` and `desc.txt`. Note that the compression level must be set to **0 - Store only**; otherwise the system cannot parse it.

### 2.2 Compression Method for Ubuntu

Use the command line to generate `bootanimation.zip` (compressing into a ZIP file in store mode under Linux).

```shell
zip -r -X -Z store bootanimation part*/* desc.txt 
```

## 3. Presetting the Animation Package in the System Source Code

Simply replace the `/OK3568-android11-source/device/rockchip/rk356x/ok3568_r/bootanimation.zip` file in the source code with your own `bootanimation.zip`.

## 4. Manual Testing Method

Use ADB to replace `/system/media/bootanimation.zip` with your prepared `bootanimation.zip`.

```shell
#PC
adb root && adb remount && adb push bootanimation.zip /system/media/bootanimation.zip && adb shell sync && adb reboot
```
