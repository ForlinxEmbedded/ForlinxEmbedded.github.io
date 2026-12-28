# OKMX8MP Android 11 Modifying the Boot Animation

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

> **Note:** Verified on the OKMX8MP / OKMX8MM platform. Other platforms and systems may refer to it and make adjustments as needed.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/02/2025 | V1.0 | Initial Version |

## Overview

This document describes how to modify the boot animation on the OKMX8MP Android 11.0 system.

## 1.1 Locating the Boot Animation

The boot animation uses the `bootanimation.zip` archive. Search the source tree first to find its path:

```plain
forlinx@ubuntu:~/imxmm/OK8MP-android-source$ find ./ -name "bootanimation.zip"
./device/google/atv/products/bootanimations/bootanimation.zip
./device/nxp/imx8m/evk_8mp/bootanimation.zip
./out/target/product/evk_8mp/system/media/bootanimation.zip
```

The archive exists in three paths: `out` is the output file, `device/google` is not an NXP path, so only replace the archive under `device/nxp`.

## 1.2 Creating a New Archive

+ **Note: `bootanimation.zip` contains two items, `part0` and `desc.txt`. `part0` holds the boot animation images and `desc.txt` defines the animation for `part0`.**
+ **Note: The following work is done on Windows.**
1. Create the images as required.

To replace the animated logo, use a tool to convert the animation into individual `.png` frames, create a folder named `part0`, and place the numbered PNG images in order inside it.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/android-system/okmx8mp-android11-boot-animation/1719647137884_ed508640_756c_4cdd_98fc_d07282998a56.png)

For a static display, put only one `.png` image in `part0`.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/android-system/okmx8mp-android11-boot-animation/1719647138135_a1af1064_b08f_4ccd_9300_151374df731f.png)

2. Create a text file named `desc.txt` with the following content:

```plain
1024 600 15
p 0 0 part0
```

Line 1: `1024 600` is the resolution; `15` means 15 images per second.

Line 2: `p` stands for play; the first number `0` means loop continuously, `1` means play once; the second number `0` is the delay; `part0` is the folder holding the images.

3. Compress `part0` and `desc.txt` using RAR and name the archive `bootanimation.zip`.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/android-system/okmx8mp-android11-boot-animation/1719647138355_5ecb5b0c_9b3b_4666_8d6b_70a43ab2c7c5.png)

## 1.3 Replacing and Building

1. Replace `bootanimation.zip` under `/OK8MP-android-source/device/nxp/imx8m/evk_8mp/` in the Android source tree with the `bootanimation.zip` created on Windows.
2. Perform a full build and flash the newly generated images.
3. After flashing, boot the board; the boot animation has now been replaced.
