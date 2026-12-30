# OKA40i Function Modification Application Note (Android)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKA40i-C platforms running Android 7.1. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 14/07/2022 | V1.0 | Initial Version |
| 09/12/2024 | V1.1 | Added the method for disabling the GPS function. |

## Overview

This document introduces feature modifications on the OKA40i-C development board; users can refer to it for operation.

## I. Changing the Default Screen-Off Timeout

The default screen-off timeout in Android can be modified in the source code as follows.

Open `frameworks/base/packages/SettingsProvider/res/values/defaults.xml`; in `<integer name="def_screen_off_timeout">60000</integer>`, `60000` is the screen-off time in milliseconds; the default timeout is 25 days.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/android-development/oka40i-android-function-modification/1719475198979_a84567e7_5f28_4806_8b4f_3e0f1685ce61.png)

## II. Removing the Navigation Bar and Status Bar

If you do not want the system to show the top status bar and bottom navigation bar, refer to the method below.

Open `frameworks/base/core/res/res/values/dimens.xml` in the Android source code.

1. Remove the status bar: set the status bar height to 0.

Set `status_bar_height` to `0dp`.

2. Remove the navigation bar: set the navigation bar height to 0.

Set `navigation_bar_height` and `navigation_bar_height_landscape` in the XML to `0dp`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/android-development/oka40i-android-function-modification/1719475199248_d6eef5a7_1298_4e42_aec8_08dd42de8e0f.png)

After modification, the built image flashed to the board no longer shows the status bar or navigation bar.

## III. Disabling GPS

UART2 is used for GPS by default and starts running at system boot. If you need to communicate with other devices over UART2, this may cause interference. Modify `android/device/softwinner/a40-OKA40i_C/a40_OKA40i_C.mk` to disable the GPS function as follows:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/android-development/oka40i-android-function-modification/1733721908789_0b416ac8_5d49_49ba_be55_bf6fd42f445b.png)
