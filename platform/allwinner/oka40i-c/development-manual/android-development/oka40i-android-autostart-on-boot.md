# OKA40i Auto-Start on Boot Application Note (Android)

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

## Overview

This document introduces auto-start on boot on the OKA40i-C development board; users can refer to it for operation.

## Auto-Starting an App Instead of the Launcher

Some customers want their own app to run at boot without showing the launcher; follow the steps below.

Enter `packages/apps/Launcher3` in the Android source code and open `AndroidManifest.xml`.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719475208977-3b6b08d8-ff94-4c87-8edd-c0c6a2527567.png)

Delete the line `<category android:name="android.intent.category.HOME" />` to disable Launcher3 as the home screen.

Open the `AndroidManifest.xml` of the auto-start application and add

`<category android:name="android.intent.category.HOME" />` at the corresponding position above.

After rebuilding and flashing, the home screen is not shown at boot and the application launches directly. If multiple apps contain the code above, the system asks which app to use as the home screen at boot.
