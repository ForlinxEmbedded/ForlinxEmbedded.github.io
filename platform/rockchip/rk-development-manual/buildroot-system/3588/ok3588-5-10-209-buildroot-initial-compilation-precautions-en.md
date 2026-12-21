# OK3588 5.10.209 Precautions for the Initial Buildroot Compilation

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 13/03/2026 | V1.0 | Initial release |

## Overview

When compiling Buildroot for the first time on OK3588, errors may occur due to the two configuration items `BR2_PACKAGE_QT5WEBENGINE` and `BR2_PACKAGE_NOTO_SANS_SC`.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 13/03/2026 | V1.0 | Initial release |

## Problem Description

When users compile Buildroot for the first time with the source code, the following two errors may occur:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-initial-compilation-precautions-en/1773391007512_46708225_d400_4dc0_a12d_39f032f67652.png)

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-initial-compilation-precautions-en/1773391029044_4467ab43_1887_4135_af65_c2ea5065828d.png)

One is caused by a problem with the Noto Sans SC font source, which prevents the source code from being downloaded; the other is caused by low computer specifications, which causes the Qt5WebEngine compilation to fail.

## Solution

```shell
 cd buildroot/
 make forlinx_ok3588_defconfig
 make menuconfig ARCH=arm64
 # Find the following two options in the graphical configuration interface and disable them; use "/" to search in the GUI
 BR2_PACKAGE_QT5WEBENGINE BR2_PACKAGE_NOTO_SANS_SC
 # Save and exit
 make savedefconfig
 cd ..
 ./build.sh buildroot
 ./build.sh updateimg
```

The above is the solution when Qt5WebEngine is not used. If it must be used and the computer specifications cannot be improved, try the following:

```shell
rm -r output/forlinx_ok3588/build/qt5webengine-5.15.10/
cd package/qt5/qt5webengine
vi qt5webengine.mk
# Modify according to the image below, then recompile Buildroot
```

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3588/ok3588-5-10-209-buildroot-initial-compilation-precautions-en/1773391417198_b5b81b48_9508_4bea_aa27_6f46db7cf18b.png)
