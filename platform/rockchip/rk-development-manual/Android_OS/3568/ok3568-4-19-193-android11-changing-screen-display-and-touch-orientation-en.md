# OK3568 4.19.193 Android 11 Changing the Screen Display and Touch Orientation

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

## Changing the Screen Display and Touch Orientation

### 1. Changing the Screen Display Orientation

Open `/device/rockchip/rk356x/BoardConfig.mk` in the source directory and modify the configuration:

```text
SF_PRIMARY_DISPLAY_ORIENTATION := 0/90/180/270
```

- `0` — landscape
- `90` — rotate 90 degrees clockwise
- `180` — rotate 180 degrees clockwise
- `270` — rotate 270 degrees clockwise

![Display orientation configuration](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-changing-screen-display-and-touch-orientation-en/1719473987045_314bfae1_92e9_4d2a_aa68_e8f6efb3d54a.png)

Perform a full build:

```bash
forlinx@ubuntu: ~/3568/OK3568-android11-source $ source build/envsetup.sh
forlinx@ubuntu: ~/3568/OK3568-android11-source $ lunch ok3568_r-userdebug
forlinx@ubuntu: ~/3568/OK3568-android11-source $ ./build.sh -UKAup
```

Flash the `update.img` file in the `/OK3568-android11-source/IMAGE/OK3568_R_USERDEBUG_OK3568-C-ANDROID__20220801.1813/IMAGES/` directory.

### 2. Changing the Screen Touch Orientation

Edit `TouchInputMapper.cpp` under `frameworks/native/services/inputflinger/reader/mapper/`, add `#include <cutils/properties.h>`, and add the rotation reading code (`property_get("persist.vendor.orientation", ...)` and `atoi`).

![TouchInputMapper.cpp modification](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-changing-screen-display-and-touch-orientation-en/1719473987369_ae64b621_8eca_4d69_915e_07c1a365dc49.bmp)

![Rotation code addition](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-changing-screen-display-and-touch-orientation-en/1719473987679_988333fa_7efa_47c8_8f83_3d38e231cdf7.bmp)

Add the `switch (currentrotation)` logic as shown below.

![Rotation switch logic](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-changing-screen-display-and-touch-orientation-en/1719473988161_79e5362f_9bb2_4358_946a_f18a75fd65c5.bmp)

> **Note:** This method flips touch dynamically by setting all options to 180 degrees; you can flip according to actual conditions.

Add the `mSurfaceOrientation` switch logic as shown below.

![Surface orientation logic](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-changing-screen-display-and-touch-orientation-en/1719473988662_15e94efa_597c_404e_92bb_675b6597595c.bmp)

Save and exit.

![Saving the file](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-changing-screen-display-and-touch-orientation-en/1719473989058_4b9f1a38_0322_4ad7_aae2_2d58e2f7a756.bmp)

Then edit `property_contexts` under `device/rockchip/rk356x/sepolicy_ebook/` and `fstab.in` under `device/rockchip/common/scripts/fstab_tools/`.

![property_contexts modification](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-changing-screen-display-and-touch-orientation-en/1719473989511_38d57b94_cf1b_45e0_b993_de7e74f4d572.bmp)

Compare and delete the extra part of the highlighted statement.
