# OKT507 Display Interface (Android Application Note)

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
| 18/07/2022 | V1.0 | Initial Version |
| 21/11/2022 | V1.1 | Added "Setting the Forlinx LVDS Panel as the Default Boot Display" and "Booting Directly to HDMI". |
| 20/04/2024 | V1.2 | Added "Touch Rotation Method". |

## Overview

This document introduces the display interface on the OKT507-C development board; users can refer to it for operation.

## I. Replacing the Static Boot Logo and Boot Animation

The boot logo on the OKT507 platform has two stages: the U-Boot stage logo and the kernel stage logo. If the same logo image is used for both, the transition is seamless.

1. Replacing the OKT507 Static Boot Logo

To change the U-Boot logo, replace `longan/device/config/chips/t507/boot-resource/boot-resource/bootlogo.bmp`. If the logo is smaller than the screen, the remaining area is filled with a black background; to avoid image scaling distortion or black borders, choose a logo image with the same dimensions as the screen.

After replacing the static boot logo, rebuild and package the image.

```text
$ cd /work/OKT507-android-source/longan
$ ./build.sh config
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-display-android-application-note/1728458626345_1c808d2a_a41e_4c34_a623_6725700e2391.png)

Enter 0 in the terminal to select Android.

```text
$ ./build.sh 
$ cd /work/OKT507-android-source/android
$ source build/envsetup.sh
$ lunch okt507_c-userdebug
$ extract-bsp
$ make –j4
$ pack
```

Flash the firmware `longan/out/t507_android10_okt507_uart0.img`.

Note: The logo dimensions must not exceed the `fbX_width` and `fbX_height` property values in the device tree.

In the following interface, set the `fbX_width` and `fbX_height` property values:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-display-android-application-note/1728458626715_02b545d8_072b_4afd_9f00_b40192ff67af.png)

2. Replacing the OKT507 Boot Animation Logo

To change the boot animation logo, replace `device/softwinner/mercury-common/bootanimation.zip`.

If the logo is smaller than the screen, the remaining area is filled with a black background; in full-screen mode, an image smaller than the screen is scaled up. To avoid scaling distortion or black borders, choose a logo image with the same dimensions as the screen.

The specific steps are as follows:

1. Create a directory named `part0` and a file named `desc.txt`; store PNG images in `part0`.

2. Add the following content to `desc.txt`:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-display-android-application-note/1728458626964_3db0ed44_0e60_45e5_b51b_3d702ee1343b.png)

800 and 480 are the width and height of the PNG images, respectively.

1. Use compression software to add `part0` and `desc.txt` to an archive named `bootanimation.zip`, choosing ZIP format and compression level "0 - Store only":

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-display-android-application-note/1728458627184_0688ce21_c3e8_4c09_a94a_3f0abd6082db.png)

2. Simply replace `device/softwinner/mercury-common/bootanimation.zip` with this file, then rebuild the kernel and flash it.

## II. Setting a Forlinx LVDS Panel as the Default Boot Display

To set a **Forlinx LVDS panel** as the default boot display, open `OKT507-android-source/longan/device/config/chips/t507/configs/default/env.cfg` in the Android source code and modify it as follows:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-display-android-application-note/1728459668180_006e329f_3dc1_4acc_a832_4e2b2390623f.png)

Note: This method applies only to the Forlinx 10.1-inch single 8-lane LVDS panel.

## III. Booting with HDMI Standalone Display by Default

To set HDMI standalone display as the default in Android, open `OKT507-android-source/longan/device/config/chips/t507/configs/default/env.cfg` in the Android source code and add the following content at the end of the file.

Example: 1080P parameter settings are as follows

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-display-android-application-note/1728458627682_62c2a1e4_e40b_4529_9fb4_0a3dfa05bbd9.png)

Note: The figure above sets 1920*1080P resolution. Only supported resolutions can be added; other HDMI-supported resolutions are 1280*720P, 3840*2160P, and 4096*2160P.

## IV. Touch Rotation

Add the system property `persist.sys.hwrotation` and rotate the touch direction according to this property.

`persist.sys.panel.flip` sets the initial orientation of touch; alternatively, you can add a touchscreen rotation option in Settings for user convenience by simply modifying this value.

Modify the upper layer of the Android input event: `framework/native/services/inputflinger/InputReader.cpp`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-display-android-application-note/1728458628006_6dbe94b7_5fc7_4d1e_9e44_9f3b702d9796.png)

Add the code shown in the red box below.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-display-android-application-note/1728458628335_2c61aceb_5cca_4320_9224_95d66676a285.png)

```text
		char buffer_orientation[PROP_VALUE_MAX];
        memset(buffer_orientation, 0, sizeof(buffer_orientation));
        property_get("persist.sys.panel.flip", buffer_orientation, "180");
        int cmpRet = atoi(buffer_orientation);
        ALOGE("persist.sys.hwrotation~~~~~~~~~~~~~~~~~~~~~~~~~ = %d",cmpRet);
        ALOGE("fy-1: mViewport.orientation----------------------- = %d",mViewport.orientation);
        if (cmpRet == 0)
        {
                mViewport.orientation = mViewport.orientation + DISPLAY_ORIENTATION_0;
        }
        else if(cmpRet == 90)
        {
            mViewport.orientation = mViewport.orientation  + DISPLAY_ORIENTATION_90;
        }
        else if(cmpRet == 180)
        {
            mViewport.orientation = mViewport.orientation + DISPLAY_ORIENTATION_180;
        }
        else if(cmpRet == 270)
        {
            mViewport.orientation = mViewport.orientation + DISPLAY_ORIENTATION_270;
        }
        ALOGE("fy-2: mViewport.orientation----------------------- = %d",mViewport.orientation);
```

Save, then build the system to complete 180° touch rotation.
