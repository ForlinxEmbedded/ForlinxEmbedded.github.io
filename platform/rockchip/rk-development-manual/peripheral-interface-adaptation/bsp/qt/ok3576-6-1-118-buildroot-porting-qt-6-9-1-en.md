# OK3576 6.1.118 Buildroot Porting Qt 6.9.1

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 17/09/2026 | V1.0 | Initial release |

## Overview

OK3576 6.1.118 buildroot system  Porting qt6.8.1

Modified
## Buildroot source code modifications
Source download
First, go to buildroot's GitHub website ([https://github.com/buildroot/buildroot/](https://github.com/buildroot/buildroot/)) to download the latest source code. If you can't download it due to network issues, you can go to Gitee to download it: [https://gitee.com/mirrors/buildroot](https://gitee.com/mirrors/buildroot). I downloaded the 2026.05x branch, and you can download it as needed. The Qt version of this branch is Qt 6.9.1[buildroot-2026.05.x.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/45411062/1789610895094-27335f4c-5b9f-4ab0-a1e9-32e797372695.zip)

Delete the previous qt6 first.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/qt/ok3576-6-1-118-buildroot-porting-qt-6-9-1-en/1789611745307_460d52ab_cd2a_4283_a8bb_90bd376bdd00.png)

Locate the following path: buildroot-2026.05.x\buildroot-2026.05.x\package\qt6 and copy it to the buildroot/package/ path of the SDK.

```plain
cp /mnt/c/1111/buildroot/buildroot-2026.05.x/buildroot-2026.05.x/package/qt6/ buildroot/package/qt6-rf
```

6.1.118's SDK also contains a Qt6 package file, but it is Qt6.4. If you use Qt6.4, you can use it directly without downloading the Buildroot package mentioned above.

#### Source Code Modification
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/qt/ok3576-6-1-118-buildroot-porting-qt-6-9-1-en/1789612427718_c174868b_ce9f_4a25_b6ce_7f8991934e08.png)

#### Source Code Compilation
Compile qt6 separately, go to buildroot/output/rockchip_ok3576-c and run make qt6base

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/qt/ok3576-6-1-118-buildroot-porting-qt-6-9-1-en/1789613235223_6070c114_666c_42db_8176_619a9cc48def.png)

#### Generate Path
The tar package under buildroot/output/rockchip_ok3576-c/build/qt6base-6.9.1/ is the Qt6 package.

This path is only for the base package. If other Qt libraries need to be built, they can be configured in the configuration file. For specific methods, refer to the methods for the base package above.


##
