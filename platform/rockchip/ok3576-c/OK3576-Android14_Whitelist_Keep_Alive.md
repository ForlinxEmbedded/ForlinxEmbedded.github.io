# OK3576 Android 14 Whitelist Keep-Alive

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Disclaimer
The copyright of this manual is owned by Forlinx Embedded Technology Co., Ltd. Without the written permission of the Company, no entity or individual has the right to copy, distribute, or reproduce any part of this manual in any form. Violators will be held legally liable.

All services provided by Forlinx Embedded Co., Ltd. are intended to assist users in accelerating the development of their products. Any programs, documents, test results, solutions, support, and other materials and information provided during the service process are for reference only. Users have the right not to use them or to modify them for their own reference. The company does not provide any guarantees regarding completeness, reliability, etc. The company shall not be held liable for any special, incidental, or indirect losses incurred by users during their use for any reason.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20241108 | V1.0 | Initial release |

## Overview

The purpose of application keep-alive is to keep an app running continuously in the background and restart it when its process is killed. The current implementation ensures that processes in the whitelist are not restricted by the OOM Killer (Out Of Memory Killer), Low Memory Killer, Freeze (process freezing), forced stop from the Android UI, or screen-off. When a whitelisted process is manually killed (for example, swiped away from the UI or killed via the shell terminal), the app process in the whitelist can be restarted.

## Application Scope

This document mainly applies to the Android 14 operating system on the Forlinx OK3576-C platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## How to Use

### 1. Whitelist Control Interface

The external interface of the whitelist is defined in the `WhiteAppProcessListManagerService` class. `WhiteAppProcessListManagerService` is the system service for the whitelist, including control interfaces and a monitoring thread, located at `frameworks/base/services/core/java/com/android/server/whiteappprocesslist/WhiteAppProcessListManagerService.java`.

There are currently two whitelist control interfaces: `setWhiteAppProcessList` for adding a process name to the whitelist, and `getWhiteAppProcessList` for obtaining the whitelist.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-Android14_Whitelist_Keep_Alive/1773449375300_a753eca6_946c_4be8_9db6_77ab5ff5f857.png)

Currently, the `com.forlinx.logtest` test app is added to the whitelist in the constructor of `WhiteAppProcessListManagerService`.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-Android14_Whitelist_Keep_Alive/1773449394011_e5ee5c68_e8f2_4dad_b0f0_651fafe18bf4.png)

### 2. Whitelist Monitoring Service

The monitoring service restarts whitelisted processes when they are manually killed (for example, swiped away from the UI or killed via the shell terminal), and sends a `StartMode` message to the process via an Intent. This tells the process that it was restarted by the monitoring service, so the app can handle different launch modes accordingly.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-Android14_Whitelist_Keep_Alive/1773449412017_33af11fb_c8b1_4c82_be9a_39131c9db36a.png)

### 3. Test App

The test app `logtest` receives the `StartMode` message in its `onCreate` function and checks whether the message content is `Background` to identify how the app was launched. If it was started by the whitelist monitoring service, it places itself in the background.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-Android14_Whitelist_Keep_Alive/1773449426049_53a1c131_5f05_48c4_82c7_36e6761b2c07.png)

The test app `logtest` also has a test thread that prints an incrementing counter every 1 second, which can be viewed through `logcat`, so you can clearly confirm that the app is still running continuously in the background.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/ok3576-c/OK3576-Android14_Whitelist_Keep_Alive/1730963683037_8e0e331e_17b2_406b_949c_ea9c838fc1b9.jpg)

## Additional Notes and Recommendations

Currently, the whitelist monitoring service does not automatically start whitelisted processes at boot; the process must be manually launched once before the whitelist mechanism is triggered. If auto-start at boot is desired, it can be launched via an Intent in `WhiteAppProcessListManagerService`, following the method used by the monitoring service to start processes. At present, all whitelist operations are performed in the monitoring service. If users want to control the whitelist from an app, they can package the management class of the whitelist system service as a JAR interface for more flexible control, but this is not recommended.
