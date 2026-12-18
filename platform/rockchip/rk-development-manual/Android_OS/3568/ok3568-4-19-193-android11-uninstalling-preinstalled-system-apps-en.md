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

![Deleting the dogdog folder](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719540615719-7774422c-a192-4d4a-827a-f66f3fccc879.png)

### 2. Deleting the Installation Configuration

Modify `/OK3568-android11-source/device/rockchip/rk356x/ok3568_r/ok3568_r.mk` and delete `dogdog \`.

![Deleting the configuration entry](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719540616045-a8e03b0b-4e39-49a4-9b5b-53a6779ad8ce.png)

### 3. Deleting Intermediate Build Files

Delete the corresponding folder under `/OK3568-android11-source/out/target/product/ok3568_r/system/priv-app/`.

![Deleting intermediate files](https://cdn.nlark.com/yuque/0/2024/png/45781369/1719540616347-51aa8d01-5e0b-4d59-9779-ec5d4d8e3a7b.png)

Perform a full build again to generate `update.img`.
