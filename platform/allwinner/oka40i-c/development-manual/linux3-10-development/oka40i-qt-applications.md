# OKA40i Qt Application Notes

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKA40i-C platforms running Linux 3.10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 07/11/2023 | V1.0 | Initial Version |

## Overview

This document introduces Qt applications on the OKA40i-C development board; users can refer to it for operation.

```text
# ls /usr/bin/*gui
/usr/bin/backlight_gui   /usr/bin/rtc_gui         /usr/bin/spi_gui
/usr/bin/hello_gui       /usr/bin/serialport_gui /usr/bin/watchdog_gui
```

## Compiling Built-In Qt Applications

To compile the built-in Qt program yourself, first configure the environment required for Qt compilation; see the Qt compilation environment configuration chapter in the User Build Manual under `User Materials\Manual\`. The Forlinx virtual machine environment already has the cross-compilation and Qt environment installed. This manual uses the `CameraUI` program provided by Allwinner as an example to illustrate how to compile and run built-in applications.

Test program source path: `lichee/buildroot-201611/target/user_rootfs_misc/OKA40i_C/qt_demo`

You can also extract `User Materials\Linux\Test Programs\user_rootfs_apps.tar.gz` to `/home/forlinx/` on the development environment.

1. Click File -> Open File or Project in Qt Creator; in the pop-up window select `home/forlinx/user_rootfs_misc/OKA40i_C/qt_demo/CameraUI/CameraUI.pro` and click Open, as shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-qt-applications/1728715220877_88756917_7710_4511_ba8e_d4ea65c35ebf.png)

1. If a window asks whether to keep the original environment settings, select No, as shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-qt-applications/1728715221182_e5feca6e_40f3_4fdd_811d_1ad24a050251.png)

1. The Configure Project window appears; check the configured kit and click Configure Project to enter the Edit interface automatically, as shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-qt-applications/1728715221417_d00781f2_eb36_48f1_9607_37138535b251.png)

You can view the project content; at this point specify the current path of the library files in `CameraUI.pro`:

```text
LIBS+=-L/home/forlinx/user_rootfs_misc/OKA40i_C/sdk_lib/libs_hf/ -lsdk_compose  -lsdk_disp  -lsdk_dvr  -lsdk_g2d -lsdk_player  -lsdk_tr
LIBS+=-L/home/forlinx/user_rootfs_misc/OKA40i_C/sdk_lib/cedarx/lib/
```

As shown in the figure:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-qt-applications/1728715221764_5a3e0302_7743_4259_97e3_984a0d83e373.png)

If the two errors shown above occur, copy the `libsdk.so` library file (see attachment) to the following directory:

`/home/forlinx/user_rootfs_misc/OKA40i_C/sdk_lib`, then compile again.

After compilation, the newly generated `CameraUI` binary appears in the output path:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-qt-applications/1728715222048_6471aa5d_db94_4fae_be58_9470bdfbf258.png)
