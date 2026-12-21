# OK3506 6.1.99 Buildroot Displaying Chinese Characters in Qt Applications

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/03/2026 | V1.0 | Initial release |

## 1. Introduction

When a Qt application containing Chinese text is opened on OK3506, all the text appears as empty boxes. This is because the system does not include a Chinese font by default. Adding a font resolves the issue.

## 2. Modification Method

1. Download a Chinese font. The WenQuanYi Micro Hei font is provided here: [wqy-microhei.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2026/rar/45201767/1773968468323-ab36c4d8-fd72-4a23-839f-9c4a1805ab4e.rar)
2. Copy the font to `/usr/share/fonts` on the development board and set the correct permissions:

```text
root@ok3506-buildroot:/# cp /run/media/sda1/3506-ldjk/wqy-microhei.ttf /usr/share/fonts
root@ok3506-buildroot:/# cd /usr/share/fonts
root@ok3506-buildroot:/usr/share/fonts# chmod 644 wqy-microhei.ttf 
```

3. Copy the Chinese Qt application to the development board and run it:

```text
root@ok3506-buildroot:/# cp /run/media/sda1/3506-ldjk/can3506-ch ./
root@ok3506-buildroot:/# killall demo_lvgl
root@ok3506-buildroot:/# ./can3506-ch
```

![Qt application displaying Chinese characters](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-displaying-chinese-characters-in-qt-applications-en/1773968529918_203e9911_c2b0_4236_b813_f7ffeec06ba0.png)
