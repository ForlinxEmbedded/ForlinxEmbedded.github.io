# OK3568 4.19.206 Android 11 Boot Animation

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## 1. Animation File Introduction

The Android boot animation is the `bootanimation.zip` file, which contains two parts: `part0` and `desc.txt`.

The `part0` folder stores images with the same resolution as the screen, named with increasing numbers.
![part0 folder](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-boot-animation-detailed-en/1731744315628_22335df6_4aed_407e_9f19_e26546529ecc.png)

The `desc.txt` file configures how the images are played.
![desc.txt file](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/android-os/3568/ok3568-4-19-206-android11-boot-animation-en/d48_18_img002.png)

- `720` is the screen resolution width
- `1280` is the screen resolution height
- `7` means 7 images are played per second
- `p` means play
- the first number `0` means loop playback, `1` means play once
- the second number `0` means the delay time
- `Part0` is the folder that stores the images

## 2. Compressing the Folder into a bootanimation.zip File
![Compressing the folder](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-boot-animation-detailed-en/1731744315806_e4aabb61_f66f_4191_96a4_a9f19ca94375.png)

When compressing into `bootanimation.zip`, select both `part0` and `desc.txt` and right-click to create the ZIP file. Otherwise, an extra folder will be added after extraction. Double-click `bootanimation.zip` to make sure it contains only `part0` and `desc.txt`. Note that the compression level must be set to **0 - Store only**; otherwise the system cannot parse it.

## 3. Presetting the Animation Package in the System Source Code

Simply replace the `/OK3568-android11-source/device/rockchip/rk356x/ok3568_r/bootanimation.zip` file in the source code with your own `bootanimation.zip`.

## 4. Manual Testing Method

Use ADB to replace `/system/media/bootanimation.zip` with your prepared `bootanimation.zip`, set `service.bootanim.exit` to 0, then run `start bootanim` to check the result. If it works correctly, preset it into the system.

```shell
setprop service.bootanim.exit 0;start bootanim
```
