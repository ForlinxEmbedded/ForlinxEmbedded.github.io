# OKT507 Changing the Default Display (Android Application Note)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKT507-C platforms running Android 10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 21/11/2022 | V1.0 | Initial Version |
| 01/11/2024 | V1.1 | 1. Improved the method for removing the status bar. |

## Overview

This document introduces how to change the default desktop display on the OKT507-C development board; users can refer to it for operation.

## I. Changing the Default Screen-Off Timeout

The default screen-off timeout in Android can be modified in the source code as follows:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-change-default-display-android/1719553929114_f249a67d_6997_4073_bb5b_7b519e5c60a0.png) Open the configuration file `OKT507-android-source/android/frameworks/base/packages/SettingsProvider/res/values/defaults.xml` and change `60000` in the line `<integer name="def_screen_off_timeout">60000</integer>` to the desired screen-off time in milliseconds. Modify it according to your actual needs.

## II. Removing the Navigation Bar and Status Bar

If you do not want the system to display the upper status bar and lower navigation bar, refer to the method below.

Open the configuration file `OKT507-android-source/android/frameworks/base/core/res/res/values/dimens.xml` in the OKT507 Android source code.

1. Remove the status bar: set the status bar height to 0.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-change-default-display-android/1730444044913_5105827a_3b4e_427b_8a23_617fb648751e.png)

Modify the highlighted content in the figure and set `status_bar_height` to `0dp`.

After modification, the status bar cannot be pulled down with a gesture.

2. Remove the navigation bar: set the navigation bar height to 0.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-change-default-display-android/1719553929705_4a157505_4b3f_4e49_b1e2_68c292e26c7e.png) Set `navigation_bar_height` and `navigation_bar_height_landscape` in the XML to `0dp`.

## III. Disabling the Default Mouse Right-Click Function

In OKT507-Android, the default function of the right mouse button is Back. To disable it, refer to the method below.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-change-default-display-android/1719553930000_2eb4db0a_d4f0_4a33_a9c1_1fa8a791b8a1.png) Open `OKT507-android-source/android/frameworks/native/services/inputflinger/InputReader.cpp` in the OKT507 Android source code and comment out `result |= AMOTION_EVENT_BUTTON_BACK`.
