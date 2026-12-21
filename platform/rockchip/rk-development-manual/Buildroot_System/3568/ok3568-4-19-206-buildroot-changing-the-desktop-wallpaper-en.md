# OK3568 4.19.206 Buildroot Changing the Desktop Wallpaper

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 29/09/2026 | V1.0 | Initial release |

## 1. Overview
This document describes how to replace the Matrix GUI desktop wallpaper in a Buildroot system with a Linux 4.19 kernel. It applies when the default black background needs to be replaced with a custom wallpaper.

## 2. Modification Method

### 2.1 Replace the Wallpaper Image
Copy the prepared wallpaper image to `OK3568-linux-source/buildroot/board/rockchip/ok3568/fs-overlay/usr/share/matrix-gui-2.0/images/` and rename it to `bizhi.png`.

### 2.2 Modify global.css
Open `OK3568-linux-source/buildroot/board/rockchip/ok3568/fs-overlay/usr/share/matrix-gui-2.0/css/global.css`, locate the `html` style block, and replace the `background-color` property with a `background` image property.

![global.css modification](https://cdn.nlark.com/yuque/0/2026/png/71051063/1790649629881-e6d2b690-ef7a-4f56-bcc2-360dfa749f7e.png)

```text
forlinx@ubuntu:~/work/OK3568-linux-source/buildroot/board/rockchip/ok3568/fs-overlay/usr/share/matrix-gui-2.0$ git diff
diff --git a/buildroot/board/rockchip/ok3568/fs-overlay/usr/share/matrix-gui-2.0/css/global.css b/buildroot/board/rockchip/ok3568/fs-overlay/usr/share/matrix-gui-2.0/css/global.css
index 49f7c560a..8e7ce7cf2 100755
--- a/buildroot/board/rockchip/ok3568/fs-overlay/usr/share/matrix-gui-2.0/css/global.css
+++ b/buildroot/board/rockchip/ok3568/fs-overlay/usr/share/matrix-gui-2.0/css/global.css
@@ -1,6 +1,6 @@
 html
 {
-       background-color:black;
+       background: url('../images/bizhi.png') no-repeat center center;
        color:white;
        margin:0;
        padding:0;
```

## 3. Verification
After making the changes, run `./build.sh` to rebuild the source, flash the image to the board, and verify that the wallpaper is displayed normally.

![Wallpaper verification](https://cdn.nlark.com/yuque/0/2026/jpeg/71051063/1790650554105-fe471229-9857-4486-aec0-961a7d95481e.jpeg)

## 4. Related Documents
- [OK3568 4.19.206 Buildroot Removing the Forlinx App Launcher String from the Desktop](https://forlinx-book.yuque.com/rh74yu/rkword/xzopgd5bqznwtwkf)
- [OK3568 4.19.206 Buildroot Removing the Forlinx Icon from the Desktop](https://forlinx-book.yuque.com/rh74yu/rkword/std40zgcaz0v2izb)
