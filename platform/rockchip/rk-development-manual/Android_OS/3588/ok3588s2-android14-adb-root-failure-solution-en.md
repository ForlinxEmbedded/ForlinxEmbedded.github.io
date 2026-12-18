# OK3588S2 Android 14 Solution for Adb Root Failure

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 16/10/2026 | V1.0 | Initial release |

## Overview

OK3588S2 Android 14: adb root fails; set it from the app.

## Symptom

![adb root failure symptom](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3588/ok3588s2-android14-adb-root-failure-solution-en/1792140444540_74d4387e_1479_4d8b_b520_695d51911d12.png)

On Android 14, when you log in with `adb shell`, you may find that many apps lack permissions, or the system has a read-only partition so files cannot be copied.

In this case, `adb root` login does not take effect.

## Solution

On the PC, use a tool such as AnLink to control the development board and enter the DisplayHwConfig app.

The system settings are as follows by default.

![Default system settings in DisplayHwConfig](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3588/ok3588s2-android14-adb-root-failure-solution-en/1792140601556_77f7c478_3d18_40d8_8de3_a157553704b7.png)

Select all three options.

![All three options selected](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3588/ok3588s2-android14-adb-root-failure-solution-en/1792140615445_ad945253_177a_444a_a220_273a425fb1fc.png)

Files can now be transferred normally.

![Normal file transfer after setting](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3588/ok3588s2-android14-adb-root-failure-solution-en/1792140683455_b20e1633_64e2_4a0b_9959_7ab9604c04ce.png)
