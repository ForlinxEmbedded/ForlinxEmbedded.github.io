# OK3568 5.10.160 Buildroot Switching the Chinese Input Method in a Qt Application

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 11/11/2026 | V1.0 | Initial release |

## 1. Overview
This document describes how to use the Chinese input method on a virtual keyboard in a Qt application. The examples provided by Forlinx are used as a reference.

The Forlinx source code provides two ways to implement a virtual keyboard in Qt applications:

- Method 1: Call a custom-drawn soft keyboard based on QWidget through application events.
- Method 2: Use the third-party virtual keyboard library DWKeyboard.

This document does not explain the source code in detail. It only provides a solution for implementing Chinese input in Qt applications developed from the Forlinx source. Refer to the detailed source examples for development needs.

Example source path: `OK3568-linux-sdk5.10/app/forlinx`

## 2. QWidget Custom-Drawn Soft Keyboard

![QWidget soft keyboard](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-switching-the-chinese-input-method-in-a-qt-application-en/1794359904116_9478c111_66d2_4d5b_b3a3_4f23c04d79fd.png)

`flapp` uses a custom-drawn soft keyboard:

![flapp keyboard](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-switching-the-chinese-input-method-in-a-qt-application-en/1794360057797_859e0010_5a38_42af_88ed_a5f732466d5e.png)

In `app/forlinx/flapp/src/app/main.app`, after the keyboard object is constructed, all focus changes and mouse click events are handled by the `keyboard` instance.

![Keyboard event handling](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-switching-the-chinese-input-method-in-a-qt-application-en/1794360733681_9b359d72_5d93_47e8_a632_16cfedaf0cbf.png)

The `network` application is used as an example:

![Network application 1](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-switching-the-chinese-input-method-in-a-qt-application-en/1794361274474_6e18fa5e_b13f_4f39_9348_47950b915e8b.jpeg)
![Network application 2](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-switching-the-chinese-input-method-in-a-qt-application-en/1794361316192_c27427f7_fdfa_4c7d_b520_51a34e12cced.png)

These applications support the Chinese input method by default. Refer to the source code for development needs.

## 3. DWKeyboard
Applications under `forlinx_qt` use the DWKeyboard widget to implement the virtual keyboard. Refer to the application source code for the widget API.

![DWKeyboard](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-switching-the-chinese-input-method-in-a-qt-application-en/1794362108880_9442cf29_ddd3_45a3_8c84_c44890b77f33.png)

Applications under `forlinx_qt` cannot switch to the Chinese input method by default.

![Input method issue](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-switching-the-chinese-input-method-in-a-qt-application-en/1794363190737_6af94b3d_c0b2_47bc_abfd_69166fd3ce26.png)

`app/forlinx/DWKeyboard/src/pinyindecoderservice.cpp` sets the default load path of the Chinese dictionary. If the dictionary is not present at that path on the board, the Chinese input method cannot be selected.

![Dictionary path](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-switching-the-chinese-input-method-in-a-qt-application-en/1794363029608_5fd08ce4_ed82_4c5c_b73a_f678a4aae287.png)

This can be resolved by adding the dictionary manually or changing the path in the source code. With the current Linux 5.10.160 source code, run the following commands to move the dictionary to the required path and enable Chinese input:

```text
mkdir -p /usr/local/pinyin
cp /usr/bin/qtdemo/bin/pinyin/dict_pinyin.dat /usr/local/pinyin/
cp /usr/bin/qtdemo/bin/pinyin/usr_dict.dat /usr/local/pinyin/ 2>/dev/null
```

The corresponding Chinese dictionary files are available in `source/app/forlinx/flapp/config/pinyin` and can be used directly.

![Dictionary files](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-switching-the-chinese-input-method-in-a-qt-application-en/1794363753784_e17276eb_c96b_4e6c_a387_ea7439a60914.png)

After adding the dictionary, use the language switch button at the lower left of the virtual keyboard to select the Chinese input method.

![Language switch](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-switching-the-chinese-input-method-in-a-qt-application-en/1794363969427_2a17db4c_0f11_4c30_94d1_1e10988da74c.png)
