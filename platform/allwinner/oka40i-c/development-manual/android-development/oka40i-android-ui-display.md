# OKA40i UI Display Application Note (Android)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKA40i-C platforms running Android 7.1. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 14/07/2022 | V1.0 | Initial Version |

## Overview

This document introduces UI display on the OKA40i-C development board; users can refer to it for operation.

## Changing the Boot Logo and Animation

The logo consists of two parts: the static logo and the Android boot animation. By default the static logo is the Forlinx Embedded logo and the animation is the Allwinner logo. To change them, follow the methods below.

1. Replacing the Static Logo

Use a format conversion tool to create a `.bmp` of the appropriate size and resolution and replace `bootlogo.bmp` under `lichee/tools/pack/chips/sun8iw11p1/configs/a40-OKA40i_C/` in the source directory. Make sure it is named `bootlogo.bmp`. The default logo is an 800x480 24-bit image.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/android-development/oka40i-android-ui-display/1719475204537_aae4809c_109f_43be_b270_583e3d7c72f2.png)

2. Replacing the Boot Animation

Use a tool to convert the desired animation into frame-by-frame `.png` images and package them into a ZIP. Locate the ZIP in the source code. On Windows, extract `bootanimation.zip` from `android/device/softwinner/a40-OKA40i_C/media/` to obtain `part0`, `part1`, `audio_conf.txt`, and `desc.txt`. Animation images are stored in `part0` in numbered order, named `Animation_000xx.png`, as shown in the figure:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/android-development/oka40i-android-ui-display/1719475204782_79d73412_5bd7_47c5_b79e_5fc837fc714c.png)

The images are 400x400 24-bit by default; to use other resolutions, modify the parameters in `desc.txt`. The last frame can be placed in `part1`.

Package `part0`, `part1`, `audio_conf.txt`, and `desc.txt` into a ZIP using Store (no compression) and name it `bootanimation.zip`. Put it back into the source code to replace the original file, then generate the image.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/android-development/oka40i-android-ui-display/1719475205039_fdf52d7c_b921_4110_bd80_4d66d93710af.png)

After rebuilding and flashing, both the boot logo and animation are changed.
