# OK3568 4.19.193 Android 11 Preinstalling Apps in the Android System

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## Preinstalling Apps in the Android System

### 1. Adding the APK File

Take `dogdog.apk` as an example. Create a `dogdog` folder under `/OK3568-android11-source/packages/apps/`.
![Creating the app folder](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-preinstalling-apps-en/1719540610950_354afaab_72ea_4f1d_b5da_2f95948cad2a.png)

Add an `Android.mk` file in the `dogdog` folder and place `dogdog.apk` there.
![Adding Android.mk and the APK](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-preinstalling-apps-en/1719540611442_8bfe4383_7484_46f3_80cd_aa482642c0a7.png)

The `Android.mk` content is as follows:

```makefile
LOCAL_PATH := $(call my-dir)
include $(CLEAR_VARS)
LOCAL_MODULE := dogdog
LOCAL_SRC_FILES := dogdog.apk
LOCAL_MODULE_CLASS := APPS
LOCAL_MODULE_SUFFIX := .apk
LOCAL_BUILT_MODULE_STEM := package.apk
LOCAL_CERTIFICATE := platform
LOCAL_DEX_PREOPT := false
LOCAL_PRIVILEGED_MODULE := true
include $(BUILD_PREBUILT)
```

![Android.mk content](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-preinstalling-apps-en/1719540611639_4268fdd5_cc54_4732_a0ce_fe85b2c83b16.png)

### 2. Adding the Installation Configuration

Modify `/OK3568-android11-source/device/rockchip/rk356x/ok3568_r/ok3568_r.mk` and add `dogdog \`.
![Modifying ok3568_r.mk](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-preinstalling-apps-en/1719540611914_1fb0cc9f_1d94_4ab2_900c_2d4710c2172c.png)

Rebuild the whole system to generate `update.img`; the APK can then be flashed and preinstalled normally.
