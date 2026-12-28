# OKMX8MP Android 11 Power-On Autostart Program Configuration

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

> **Note:** Verified on the OKMX8MP / OKMX8MM platform. Other platforms and systems may refer to it and make adjustments as needed.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/02/2025 | V1.0 | Initial Version |

## Overview

This document describes how to configure power-on autostart of an application on the OKMX8MP Android 11.0 system.

## 1.1 Modifying the Application

Open the application to be autostarted in Android Studio and modify `manifests/AndroidManifest.xml`, adding:

```plain
android:sharedUserId="android.uid.system"
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/android-system/okmx8mp-android11-power-on-autostart-program/1719646804922_c39d2590_5951_4685_ba90_68e7b0f739e9.png)

Add:

```plain
<category android:name="android.intent.category.HOME" />
<category android:name="android.intent.category.DEFAULT" />
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/android-system/okmx8mp-android11-power-on-autostart-program/1719646805204_e2a6634d_629e_4561_8e6f_9d63362b351d.png)

Add a signature file to the application and build the APK.

## 1.2 Modifying the Android Source

### 1.2.1 Placing the Autostart Application in the Android Source

+ **Note: `autorunapp.apk` is used as an example; change the name according to your actual application.**
1. Create the `autorunapp` folder under `OK8MP-android-source/packages/apps`:

```plain
forlinx@ubuntu:~/imx8mp/OK8MP-android-source/packages/apps$ mkdir autorunapp
```

2. Place the APK of the application to be autostarted in the `autorunapp` folder.
3. Create an `Android.mk` file in `autorunapp` with the following content:

```plain
LOCAL_PATH := $(call my-dir)
include $(CLEAR_VARS)
LOCAL_MODULE := autorunapp
LOCAL_SRC_FILES := autorunapp.apk
LOCAL_MODULE_CLASS := APPS
LOCAL_MODULE_SUFFIX := .apk
LOCAL_BUILT_MODULE_STEM := package.apk
LOCAL_CERTIFICATE := platform
LOCAL_DEX_PREOPT := false
LOCAL_PRIVILEGED_MODULE := true
include $(BUILD_PREBUILT)

```

4. Add the autostart APK name in `OK8MP-android-source/device/nxp/imx8m/evk_8mp/evk_8mp.mk`:

```plain
[……]
endif
PRODUCT_PACKAGES += \
serialporttest forlinxspitest candump cansend cangen cantest autorunapp
```

### 1.2.2 Handling the Default Android Desktop

1. Disable the default lock screen after boot.

Modify `OK8MP-android-source/frameworks/base/packages/SettingsProvider/res/values/defaults.xml`:

```plain
[……]
<bool name="def_lockscreen_disabled">true</bool>
<bool name="def_device_provisioned">false</bool>
<integer name="def_dock_audio_media_enabled">1</integer>
[……]
```

2. Hide the "Starting tablet" and progress bar prompt.

Add the following two lines in `OK8MP-android-source/packages/apps/Settings/res/layout/fallback_home_finishing_boot.xml`:

```plain
[……]
<TextView
	    android:layout_width="wrap_content"
	    android:layout_height="wrap_content"
	    android:textSize="20sp"
	    android:visibility="gone"
	    android:textColor="?android:attr/textColorPrimary"
	    android:text="@*android:string/android_start_title"/>
<ProgressBar
	    style="@android:style/Widget.Material.ProgressBar.Horizontal"
	    android:layout_width="match_parent"
	    android:layout_height="wrap_content"
	    android:layout_marginTop="12.75dp"
	    android:visibility="gone"
	    android:colorControlActivated="?android:attr/textColorPrimary"
	    android:indeterminate="true"/>
[……]
```

3. Remove the default launcher and wallpaper manager.

Modify `OK8MP-android-source/frameworks/base/core/res/res/values/config.xml`.

```plain
[……]
<!-- True if WallpaperService is enabled -->
<bool name="config_enableWallpaperService">false</bool>
[……]
```

Rename `/OK8MP-android-source/packages/apps/Launcher3/Android.mk` to `Android.mk.txt`

Rename `/OK8MP-android-source/packages/apps/ThemePicker/Android.mk` to `Android.mk.txt`

Rename `/OK8MP-android-source/packages/apps/WallpaperPicker/Android.mk` to `Android.mk.txt`

Rename `/OK8MP-android-source/packages/apps/WallpaperPicker2/Android.mk` to `Android.mk.txt`

Rename `/OK8MP-android-source/packages/apps/WallpaperPicker2/test/Android.mk` to `Android.mk.txt`

Run the following command in the source root `OK8MP-android-source$`:

```plain
forlinx@ubuntu:~/imx8mp/OK8MP-android-source$ find ./out/ -name "Launcher3*" | xargs rm -rf
forlinx@ubuntu:~/imx8mp/OK8MP-android-source$ find ./out/ -name "launcher3*" | xargs rm -rf
forlinx@ubuntu:~/imx8mp/OK8MP-android-source$ find ./out/ -name "WallpaperPicker" | xargs rm -rf
```

## 1.3 Building and Verification

Follow the steps in the compilation manual to build, flash the newly generated images, and verify that autostart takes effect.
