# OK3568 4.19.193 Android 11 OTA Upgrade

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 29/08/2025 | V1.0 | Initial release |

## Overview

This guide describes how to perform an OTA upgrade.

## 1. Full Package Upgrade

To upgrade using a USB drive with OTA, first flash the default image, then use it when compiling from source.

```plain
source build/envsetup.sh
lunch ok3568_r-userdebug
./build.sh -UKAoup
```

Among the compiled images there is a file named `ok3568_r-ota-eng.forlinx.zip`.

![Compiled OTA package](https://cdn.nlark.com/yuque/0/2024/png/45681532/1733886651981-7640487e-7b0c-49aa-bad6-68cad686d80a.png)

Rename it to `update.zip`, copy it to a USB drive, and after the board boots normally, insert the USB drive. The system will prompt that an upgrade file has been detected and ask whether to upgrade.

![Upgrade detection prompt](https://cdn.nlark.com/yuque/0/2024/png/45681532/1733886758874-bf985e7e-6dd0-4fd2-939f-8637856ceeaf.png)

After the upgrade completes, the system asks whether to delete the upgrade package.

![Prompt to delete the upgrade package](https://cdn.nlark.com/yuque/0/2024/png/45681532/1733886770161-540879ca-a110-4916-9b7c-b11df1e05259.png)

## 2. Incremental Package Upgrade

Among the compiled images there is a file named `ok3568_r-target_files-eng.forlinx.zip`; this package is the base material for an incremental upgrade package.

You can use it to create an incremental upgrade package.

```powershell
./build/tools/releasetools/ota_from_target_files -v --block -i IMAGE/OK3568_R_USERDEBUG_OK3568-C-ANDROID__20231013.1353/IMAGES/ok3568_r-target_files-eng.forlinx.zip -p out/host/linux-x86/ -k build/target/product/security/testkey IMAGE/OK3568_R_USERDEBUG_OK3568-C-ANDROID__20231013.1353/IMAGES/ok3568_r-target_files-eng.forlinx.zip 1.0.2.zip
```

![Incremental package material](https://cdn.nlark.com/yuque/0/2024/png/45681532/1733886963011-807a6eae-8f6b-4fa2-a65f-64609b08f9ff.png)

> **Note:** If the development environment uses an older version, the package may not be created; you need to update the Java version:
>
> ```bash
> sudo apt-get purge openjdk*
> sudo apt install default-jre
> ```
