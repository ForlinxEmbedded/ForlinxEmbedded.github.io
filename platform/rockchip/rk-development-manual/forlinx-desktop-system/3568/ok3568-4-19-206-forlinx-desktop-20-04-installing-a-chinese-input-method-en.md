# OK3568 4.19.206 Forlinx Desktop 20.04 Installing a Chinese Input Method

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 21/08/2024 | V1.0 | Initial release |


## Overview

Install a Chinese input method on the development board.

## 1. Introduction

This manual describes the installation of two input methods. Refer to it if you need to install an input method.

## 2. Installation Method

### 2.1 Sogou Pinyin Input Method

Download the latest Linux package from the official Sogou website:

[Sogou Input Method for Linux (sogou.com)](https://pinyin.sogou.com/linux/)

Obtain the `.deb` package, then run the following commands in a terminal:

```text
sudo apt install fcitx fcitx-table-wbpy
```text
Reboot the development board after installing fcitx.

Open **Language Support** in Settings (on first launch the system may prompt that the installation is incomplete; confirm the installation).

![](https://cdn.nlark.com/yuque/0/2024/png/45387297/1718802315497-4c401e06-27c9-494a-9c1a-b1abcd32a573.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_16%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp%2Fresize%2Cw_564%2Climit_0)

Set **Keyboard input method system** in Language Support to `fcitx`. Note that `fcitx` will not appear here unless the first step has been completed.

![](https://cdn.nlark.com/yuque/0/2024/png/45387297/1718802334730-3b3b5007-6f04-4d7b-af2f-28ed2b0a7c77.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_20%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp%2Fresize%2Cw_700%2Climit_0)

In a terminal, run `sudo dpkg -i sogoupinyin` and press Tab to auto-complete the version number (using the `.deb` package obtained in the first step), then reboot.

### 2.2 Qt qtvirtualkeyboard Input Method (Chinese not supported)

**Chinese input is not implemented with this method. Use the Sogou Pinyin method above instead.**

```text
sudo apt-get install qtvirtualkeyboard5-examples qml-module-qtquick-window2 qml-module-qt-labs-folderlistmodel qml-module-qtquick-layouts
```text
After the command completes, run the virtual keyboard test demo:

```text
/usr/lib/aarch64-linux-gnu/qt5/examples/virtualkeyboard/basic/basic
```text
The result is shown below:

![](https://cdn.nlark.com/yuque/0/2024/png/45387297/1718802387036-b1b97490-2bce-4c42-bec3-a65391ebd1b2.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_22%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp%2Fresize%2Cw_770%2Climit_0)

This method supports multiple languages **but not Chinese**. To use Chinese with it, you would need to rebuild `qtvirtualkeyboard5` to obtain a `.so` library with Chinese support; the package installed by `apt-get` does not support Chinese directly.
