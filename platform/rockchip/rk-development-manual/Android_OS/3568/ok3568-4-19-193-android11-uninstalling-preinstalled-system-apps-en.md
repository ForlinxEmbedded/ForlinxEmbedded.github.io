# OK3568 4.19.193 Android 11 Uninstalling Preinstalled System Apps

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 01/12/2023 | V1.0 | Initial release |

## Scope

This guide applies mainly to the OKT3568-C platform running the Android 11 operating system. Other platforms can also use it as a reference, but differences exist between platforms, so customers need to adapt the steps to their own use.

## Uninstalling Preinstalled System Apps

### 1. Deleting the APK File

Delete the `dogdog` folder under `/OK3568-android11-source/packages/apps/`.

![Deleting the dogdog folder](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-uninstalling-preinstalled-system-apps-en/1719540615719_7774422c_a192_4d4a_827a_f66f3fccc879.png)

### 2. Deleting the Installation Configuration

Modify `/OK3568-android11-source/device/rockchip/rk356x/ok3568_r/ok3568_r.mk` and delete `dogdog \`.

![Deleting the configuration entry](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-uninstalling-preinstalled-system-apps-en/1719540616045_a8e03b0b_4e39_49a4_9b5b_53a6779ad8ce.png)

### 3. Deleting Intermediate Build Files

Delete the corresponding folder under `/OK3568-android11-source/out/target/product/ok3568_r/system/priv-app/`.

![Deleting intermediate files](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-uninstalling-preinstalled-system-apps-en/1719540616347_51aa8d01_5e0b_4d59_9779_ec5d4d8e3a7b.png)

Perform a full build again to generate `update.img`.
