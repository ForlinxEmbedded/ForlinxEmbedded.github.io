# OKT507 Application Auto-Start (Android Application Note)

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
| 27/10/2022 | V1.0 | Initial Version |

## Overview

This document introduces application auto-start on the OKT507-C development board; users can refer to it for operation.

## Auto-Starting an App Instead of the Launcher

- Note:

- This method applies to apps that already have the platform signature and system permissions.

Some users want their own app to run at boot without showing the launcher. Follow the steps below:

1. Android system source modification

Enter `OKT507-android-source/android/packages/apps/Launcher3` and open `AndroidManifest.xml`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-app-autostart-android-application-note/1719553953093_c299b8ce_d56d_4e14_91e2_5a9dc7c60d5d.png)

Delete the line `<category android: name="android.intent.category.HOME" />` to disable Launcher3 as the home screen.

2. Application source modification

Open the `AndroidManifest.xml` of the auto-start application and add

`<category android: name="android.intent.category.HOME" />` at the corresponding position above.

The application needs the platform signature and system permissions (see the Build Manual for how to add them).

3. After rebuilding and flashing, the home screen is not shown at boot and the application launches directly. If multiple apps contain the code above, the system asks which app to use as the home screen at boot.
