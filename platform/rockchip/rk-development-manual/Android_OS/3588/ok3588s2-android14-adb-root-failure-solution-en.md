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

![adb root failure symptom](https://cdn.nlark.com/yuque/0/2026/png/45535139/1792140444540-74d4387e-1479-4d8b-b520-695d51911d12.png)

On Android 14, when you log in with `adb shell`, you may find that many apps lack permissions, or the system has a read-only partition so files cannot be copied.

In this case, `adb root` login does not take effect.

## Solution

On the PC, use a tool such as AnLink to control the development board and enter the DisplayHwConfig app.

The system settings are as follows by default.

![Default system settings in DisplayHwConfig](https://cdn.nlark.com/yuque/0/2026/png/45535139/1792140601556-77f7c478-3d18-40d8-8de3-a157553704b7.png)

Select all three options.

![All three options selected](https://cdn.nlark.com/yuque/0/2026/png/45535139/1792140615445-ad945253-177a-444a-a220-273a425fb1fc.png)

Files can now be transferred normally.

![Normal file transfer after setting](https://cdn.nlark.com/yuque/0/2026/png/45535139/1792140683455-b20e1633-64e2-4a0b-9959-7ab9604c04ce.png)
