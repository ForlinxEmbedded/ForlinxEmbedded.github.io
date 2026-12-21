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

![QWidget soft keyboard](https://cdn.nlark.com/yuque/0/2026/png/67652719/1794359904116-9478c111-66d2-4d5b-b3a3-4f23c04d79fd.png)

`flapp` uses a custom-drawn soft keyboard:

![flapp keyboard](https://cdn.nlark.com/yuque/0/2026/png/67652719/1794360057797-859e0010-5a38-42af-88ed-a5f732466d5e.png)

In `app/forlinx/flapp/src/app/main.app`, after the keyboard object is constructed, all focus changes and mouse click events are handled by the `keyboard` instance.

![Keyboard event handling](https://cdn.nlark.com/yuque/0/2026/png/67652719/1794360733681-9b359d72-5d93-47e8-a632-16cfedaf0cbf.png)

The `network` application is used as an example:

![Network application 1](https://cdn.nlark.com/yuque/0/2026/jpeg/67652719/1794361274474-6e18fa5e-b13f-4f39-9348-47950b915e8b.jpeg)
![Network application 2](https://cdn.nlark.com/yuque/0/2026/png/67652719/1794361316192-c27427f7-fdfa-4c7d-b520-51a34e12cced.png)

These applications support the Chinese input method by default. Refer to the source code for development needs.

## 3. DWKeyboard
Applications under `forlinx_qt` use the DWKeyboard widget to implement the virtual keyboard. Refer to the application source code for the widget API.

![DWKeyboard](https://cdn.nlark.com/yuque/0/2026/png/67652719/1794362108880-9442cf29-ddd3-45a3-8c84-c44890b77f33.png)

Applications under `forlinx_qt` cannot switch to the Chinese input method by default.

![Input method issue](https://cdn.nlark.com/yuque/0/2026/png/67652719/1794363190737-6af94b3d-c0b2-47bc-abfd-69166fd3ce26.png)

`app/forlinx/DWKeyboard/src/pinyindecoderservice.cpp` sets the default load path of the Chinese dictionary. If the dictionary is not present at that path on the board, the Chinese input method cannot be selected.

![Dictionary path](https://cdn.nlark.com/yuque/0/2026/png/67652719/1794363029608-5fd08ce4-ed82-4c5c-b73a-f678a4aae287.png)

This can be resolved by adding the dictionary manually or changing the path in the source code. With the current Linux 5.10.160 source code, run the following commands to move the dictionary to the required path and enable Chinese input:

```text
mkdir -p /usr/local/pinyin
cp /usr/bin/qtdemo/bin/pinyin/dict_pinyin.dat /usr/local/pinyin/
cp /usr/bin/qtdemo/bin/pinyin/usr_dict.dat /usr/local/pinyin/ 2>/dev/null
```

The corresponding Chinese dictionary files are available in `source/app/forlinx/flapp/config/pinyin` and can be used directly.

![Dictionary files](https://cdn.nlark.com/yuque/0/2026/png/67652719/1794363753784-e17276eb-c96b-4e6c-a387-ea7439a60914.png)

After adding the dictionary, use the language switch button at the lower left of the virtual keyboard to select the Chinese input method.

![Language switch](https://cdn.nlark.com/yuque/0/2026/png/67652719/1794363969427-2a17db4c-0f11-4c30-94d1-1e10988da74c.png)
