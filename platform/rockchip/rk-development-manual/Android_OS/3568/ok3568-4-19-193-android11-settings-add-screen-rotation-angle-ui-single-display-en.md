# OK3568 4.19.193 Android 11 Adding a Screen Rotation Angle UI in Settings Display (Not for Multi-Display)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 10/12/2024 | V1.0 | Initial release |

## Overview

This guide describes how to add a screen rotation angle UI in Settings.

If the customer only wants to set a default rotation angle and does not need to add a UI, refer to the following document: [OK3568 4.19.193 Android 11 Setting the Default Screen Rotation Angle (Not for Multi-Display)](https://forlinx-book.yuque.com/rh74yu/rkword/rr4gix1tglmsgnbl)

## Note

When testing with the patch, first **disable the displays you do not need in U-Boot or the device tree**; otherwise screen rotation will fail. For adding string entries, choose one of the methods.

- The **entries that do not show the current rotation state** correspond to **modifying the system variable to rotate the screen (no reboot needed after rotation)**.
- The **entries that show the current rotation state** correspond to **modifying a custom variable to rotate the screen (the machine reboots automatically after rotation)**.

For example, if you want the effect of modifying the system variable to rotate the screen (no reboot needed), the entries added in steps 1 and 2 should be **the entries that do not show the current rotation state**; otherwise the added service cannot find the corresponding entries and Settings will crash. The same applies to entries for modifying a custom variable to rotate the screen.

## 1. Adding String Entries (choose 1 of 2)

### 1. Method That Does Not Show the Current Rotation State

Source path: `packages/apps/Settings/res/values/strings.xml`

```xml
//Names and descriptions for rotation options
<string name="screen_rotate_title">Screen rotate</string>
<string name="screen_rotate_summary">Control screen orientation</string>
```

Source path: `packages/apps/Settings/res/values-zh-rCN/strings.xml`

```xml
//Use the same Chinese entry as above
<string name="screen_rotate_title">Screen rotation</string>
<string name="screen_rotate_summary">Control the screen orientation</string>
```

Source path: `packages/apps/Settings/res/values/arrays.xml`

```xml
//Add menu options，translatable="false"Chinese string entries do not need to be configured
<string-array name="screen_rotate_entries">
  <item>0</item>
  <item>90</item>
  <item>180</item>
  <item>270</item>
</string-array>

<string-array name="screen_rotate_values" translatable="false">
  <item>0</item>
  <item>90</item>
  <item>180</item>
  <item>270</item>
</string-array>
```

Source path: `packages/apps/Settings/res/values-zh-rCN/arrays.xml`

```xml
//Use the same Chinese entry as above
<string-array name="screen_rotate_entries">
  <item>0</item>
  <item>90</item>
  <item>180</item>
  <item>270</item>
</string-array>
```

### 2. Method That Shows the Current Rotation State

```diff
diff --git a/apps/Settings/res/values-zh-rCN/arrays.xml b/apps/Settings/res/values-zh-rCN/arrays.xml
index 811911b3d..312c00b04 100644
--- a/apps/Settings/res/values-zh-rCN/arrays.xml
+++ b/apps/Settings/res/values-zh-rCN/arrays.xml
@@ -48,6 +48,14 @@
     <item msgid="6258291104689105723">"10 minutes"</item>
     <item msgid="6231662826434607130">"30 minutes"</item>
   </string-array>
+    <!-- added by -->
+    <string-array name="dream_screen_rotation_entries">
+    <item>"No rotation"</item>
+    <item>"Rotate 90 degrees"</item>
+    <item>"Rotate 180 degrees"</item>
+    <item>"Rotate 270 degrees"</item>
+  </string-array>
+
     <!-- no translation found for dark_ui_scheduler_preference_titles:0 (7465697698048662118) -->
     <!-- no translation found for dark_ui_scheduler_preference_titles:1 (4057198235664064478) -->
     <!-- no translation found for dark_ui_scheduler_preference_titles:2 (8842756744447000897) -->
diff --git a/apps/Settings/res/values-zh-rCN/strings.xml b/apps/Settings/res/values-zh-rCN/strings.xml
index f93320c0a..fee4dd51e 100644
--- a/apps/Settings/res/values-zh-rCN/strings.xml
+++ b/apps/Settings/res/values-zh-rCN/strings.xml
@@ -1253,6 +1253,11 @@
     <string name="screen_timeout" msgid="7709947617767439410">"Screen timeout"</string>
     <string name="screen_timeout_title" msgid="785134393520893049">"Turn off screen"</string>
     <string name="screen_timeout_summary" msgid="5558778019594643427">"After <xliff:g id="TIMEOUT_DESCRIPTION">%1$s</xliff:g> of inactivity"</string>
+    <!-- added by forlinx -->
+    <!-- <string name="screen_rotation" msgid="7709947617767439409">"Rotate screen"</string> -->
+    <string name="screen_rotation_title" msgid="785134393520893048">"Screen rotation"</string>
+    <string name="screen_rotation_summary" msgid="5558778019594643426">"Current angle: <xliff:g id="SCREEN_ROTATION_DESCRIPTION">%1$s</xliff:g> degrees"</string>
+
     <string name="wallpaper_settings_title" msgid="5635129851136006383">"Wallpaper"</string>
     <string name="style_and_wallpaper_settings_title" msgid="7580575814098427579">"Styles and Wallpapers"</string>
     <string name="wallpaper_settings_summary_default" msgid="7569803705735001813">"Default"</string>
diff --git a/apps/Settings/res/values/arrays.xml b/apps/Settings/res/values/arrays.xml
index 035feed6e..3d2e35421 100644
--- a/apps/Settings/res/values/arrays.xml
+++ b/apps/Settings/res/values/arrays.xml
@@ -100,6 +100,22 @@
         <item>1800000</item>
     </string-array>

+    <!-- Display settings.  The delay in inactivity before the dream is shown. These are shown in a list dialog. -->
+    <string-array name="dream_screen_rotation_entries">
+        <item>0</item>
+        <item>90 </item>
+        <item>180</item>
+        <item>270</item>
+    </string-array>
+
+    <!-- Display settings.  The delay in inactivity before the dream is shown. These are shown in a list dialog. -->
+    <string-array name="dream_screen_rotation_values" translatable="false">
+        <item>0</item>
+        <item>90 </item>
+        <item>180</item>
+        <item>270</item>
+    </string-array>
+
     <!-- Dark theme scheduling preferences  [CHAR LIMIT=NONE] -->
     <string-array name="dark_ui_scheduler_preference_titles">
         <!-- 0: None -->
diff --git a/apps/Settings/res/values/strings.xml b/apps/Settings/res/values/strings.xml
index cf7ef8c04..025e985fe 100644
--- a/apps/Settings/res/values/strings.xml
+++ b/apps/Settings/res/values/strings.xml
@@ -2884,6 +2884,14 @@
     <string name="screen_timeout_title">Screen turns off</string>
     <!-- Sound & display settings screen, setting option summary to change screen timeout -->
     <string name="screen_timeout_summary">After <xliff:g id="timeout_description">%1$s</xliff:g> of inactivity</string>
+    <!-- added by forlinx -->
+    <!-- Sound & display settings screen, setting option name to change screen timeout -->
+    <!-- <string name="screen_rotation">Screen rotation</string> -->
+    <!-- Sound & display settings screen, setting option name to change screen timeout [CHAR LIMIT=30] -->
+    <string name="screen_rotation_title">Screen rotation opt</string>
+    <!-- Sound & display settings screen, setting option summary to change screen timeout -->
+    <string name="screen_rotation_summary">Current screen rotation angle <xliff:g id="screen_rotation_description">%1$s</xliff:g> is degrees</string>
+
     <!-- Wallpaper settings title [CHAR LIMIT=30] -->
     <string name="wallpaper_settings_title">Wallpaper</string>
     <!-- Styles & Wallpapers settings title [CHAR LIMIT=30] -->
@@ -7738,6 +7746,9 @@
     <!-- List of synonyms for the display timeout (how long until the screen turns off) setting, used to match in settings search [CHAR LIMIT=NONE] -->
     <string name="keywords_screen_timeout">screen, lock time, timeout, lockscreen</string>
+    <!-- List of synonyms for the display timeout (how long until the screen turns off) setting, used to match in settings search [CHAR LIMIT=N
ONE] -->
+    <string name="keywords_screen_rotation">screen, rotation</string>
+
     <!-- List of synonyms for Storage settings (everything related to storage on the device), used to match in settings search [CHAR LIMIT=NONE] -->
     <string name="keywords_storage_settings">memory, cache, data, delete, clear, free, space</string>
```

## 2. Adding the Menu UI (choose 1 of 2)

**If you chose the entries that do not show the current rotation state earlier, you must also choose the menu UI that does not show the current rotation state.** The same applies below.

Source path: `packages/apps/Settings/res/xml/display_settings.xml`

### 1. Method That Does Not Show the Current Rotation state:

```xml
<SwitchPreference
  android:key="auto_rotate"
  android:title="@string/accelerometer_title"
  settings:keywords="@string/keywords_auto_rotate" settings:controller="com.android.settings.display.AutoRotatePreferenceController" />

<--NewAdd，usestring entrypopulate the menu-->
  <ListPreference
    android:key="screen_rotate"
    android:title="@string/screen_rotate_title"
    android:summary="@string/screen_rotate_summary"
    android:persistent="false"
    android:entries="@array/screen_rotate_entries"
    android:entryValues="@array/screen_rotate_values"
    />

  <Preference
    android:key="color_mode"
    android:title="@string/color_mode_title"
    android:fragment="com.android.settings.display.ColorModePreferenceFragment"
    settings:controller="com.android.settings.display.ColorModePreferenceController"
    settings:keywords="@string/keywords_color_mode" />
```

### 2. Method That Shows the Current Rotation state:

```diff
diff --git a/apps/Settings/res/xml/display_settings.xml b/apps/Settings/res/xml/display_settings.xml
index 77ff24715..700e4cd02 100644
--- a/apps/Settings/res/xml/display_settings.xml
+++ b/apps/Settings/res/xml/display_settings.xml
@@ -70,6 +70,14 @@
android:entries="@array/dream_timeout_entries"
android:entryValues="@array/dream_timeout_values"
settings:keywords="@string/keywords_screen_timeout" />
+    <!-- added by forlinx -->
+    <com.android.settings.display.ScreenRotationListPreference
       +        android:key="screen_rotation"
  +        android:title="@string/screen_rotation"
  +        android:summary="@string/screen_rotation_summary"
  +        android:entries="@array/dream_screen_rotation_entries"
  +        android:entryValues="@array/dream_screen_rotation_values"
  +        settings:keywords="@string/keywords_screen_rotation" />

  <Preference
    android:key="adaptive_sleep_entry"
```

## 3. Adding the Selection Logic (choose 1 of 2)

Create a `ScreenRotationPreferenceController` class to implement the rotation logic. There are two ways to modify it; choose either one below.

### 1) Modifying the System Variable to Rotate the Screen (no Reboot Needed After rotation)

The key lies in modifying the native database variable `Settings.System.USER_ROTATION`; values 0, 1, 2, and 3 correspond to rotations of 0, 90, 180, and 270 degrees respectively. Modifying this value also rotates touch input, so there is no need to modify touch separately.

Source path: `packages/apps/Settings/src/com/android/settings/display/ScreenRotationPreferenceController.java`

```java
package com.android.settings.display;

import android.content.Context;

import android.provider.Settings;
import android.view.Surface;

import com.android.settings.core.PreferenceControllerMixin;
import com.android.settingslib.core.AbstractPreferenceController;

import androidx.preference.ListPreference;
import androidx.preference.Preference;

public class ScreenRotationPreferenceController extends AbstractPreferenceController implements
        PreferenceControllerMixin, Preference.OnPreferenceChangeListener {
    private static final String TAG = "ScreenRotationPreferenceController";

    private final String mScreenRotationKey;

    public ScreenRotationPreferenceController(Context context, String key) {
        super(context);
        mScreenRotationKey = key;
        Settings.System.putInt(mContext.getContentResolver(), Settings.System.ACCELEROMETER_ROTATION, 0);
    }

    @Override
    public boolean isAvailable() {
        return true;
    }

    @Override
    public String getPreferenceKey() {
        return mScreenRotationKey;
    }

    @Override
    public void updateState(Preference preference) {
        ListPreference pref = (ListPreference) preference;
        int index = Settings.System.getInt(mContext.getContentResolver(), Settings.System.USER_ROTATION, 0);
        pref.setValueIndex(index);
    }


    @Override
    public boolean onPreferenceChange(Preference preference, Object newValue) {
        setScreenRotation(preference, (String) newValue);
        return true;
    }

    private void setScreenRotation(Preference preference, String value) {
        int rotation = Surface.ROTATION_0;
        switch (value) {
            case "0":
                rotation = Surface.ROTATION_0;
                break;
            case "90":
                rotation = Surface.ROTATION_90;
                break;
            case "180":
                rotation = Surface.ROTATION_180;
                break;
            case "270":
                rotation = Surface.ROTATION_270;
                break;
        }
        Settings.System.putInt(mContext.getContentResolver(), Settings.System.USER_ROTATION, rotation);
        preference.setSummary(value);
    }
}
```

After this modification, the screen may rotate back to 0 degrees; you also need to comment out the angle-locking method in `NavigationBarFragment`.

Source path: `frameworks/base/packages/SystemUI/src/com/android/systemui/statusbar/phone/NavigationBarFragment.java`

```diff
@@ -539,7 +539,7 @@ public class NavigationBarFragment extends LifecycleFragment implements Callback
             // Reset user rotation pref to match that of the WindowManager if starting in locked
             // mode. This will automatically happen when switching from auto-rotate to locked mode.
             if (display != null && rotationButtonController.isRotationLocked()) {
-                rotationButtonController.setRotationLockedAtAngle(display.getRotation());
+                // rotationButtonController.setRotationLockedAtAngle(display.getRotation());
             }
         } else {
             mDisabledFlags2 |= StatusBarManager.DISABLE2_ROTATE_SUGGESTIONS;
```

### 2) Modifying a Custom Variable to Rotate the Screen (the Machine Reboots Automatically After rotation)

The custom variable `persist.vendor.orientation` is used to define the screen rotation angle and touch rotation angle; you need to add touch rotation yourself.

#### Adding a Custom Variable to Control Touch and Screen Rotation

Source path: `device/rockchip/rk356x/rk356x.prop`

```diff
 ro.vendor.rk_sdk=1
+persist.vendor.orientation=0
 persist.sys.timezone=Asia/Shanghai
 persist.sys.language=zh
 persist.sys.country=CN
```

#### Disabling selinux_enforcing

Because a shell command is used to reboot, SELinux must be set to permissive mode.

Source path: `device/rockchip/common/BoardConfig.mk`

```diff
 BOARD_MKBOOTIMG_ARGS :=
 BOARD_PREBUILT_DTBOIMAGE ?= $(TARGET_DEVICE_DIR)/dtbo.img
 BOARD_ROCKCHIP_VIRTUAL_AB_ENABLE ?= false
-BOARD_SELINUX_ENFORCING ?= true
+BOARD_SELINUX_ENFORCING ?= false
```

#### Adding the Option Logic

Source path: `packages/apps/Settings/src/com/android/settings/display/ScreenRotationPreferenceController.java`

```java
/*
 * Copyright (C) 2016 The Android Open Source Project
 *
 * Licensed under the Apache License, Version 2.0 (the "License"); you may not use this file
 * except in compliance with the License. You may obtain a copy of the License at
 *
 *      http://www.apache.org/licenses/LICENSE-2.0
 *
 * Unless required by applicable law or agreed to in writing, software distributed under the
 * License is distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF ANY
 * KIND, either express or implied. See the License for the specific language governing
 * permissions and limitations under the License.
 */
package com.android.settings.display;

import android.app.admin.DevicePolicyManager;
import android.content.Context;
import android.os.UserHandle;
import android.os.UserManager;
import android.os.SystemProperties;
import android.provider.Settings;
import android.util.Log;

import java.io.IOException;
import androidx.preference.Preference;

import com.android.settings.R;
import com.android.settings.core.PreferenceControllerMixin;
import com.android.settingslib.RestrictedLockUtils;
import com.android.settingslib.RestrictedLockUtils.EnforcedAdmin;
import com.android.settingslib.RestrictedLockUtilsInternal;
import com.android.settingslib.core.AbstractPreferenceController;



public class ScreenRotationPreferenceController extends AbstractPreferenceController implements
        PreferenceControllerMixin, Preference.OnPreferenceChangeListener {

    private static final String TAG = "ScreenRotationPrefContr";
    private static final String SCREEN_ROTATION = "persist.vendor.orientation";

    private final String mScreenRotationKey;

    public ScreenRotationPreferenceController(Context context, String key) {
        super(context);
        mScreenRotationKey = key;
    }

    @Override
    public boolean isAvailable() {
        return true;
    }

    @Override
    public String getPreferenceKey() {
        return mScreenRotationKey;
    }

    @Override
    public void updateState(Preference preference) {
        final ScreenRotationListPreference ScreenRotationListPreference = (ScreenRotationListPreference) preference;
        long currentRotation = SystemProperties.getLong("persist.vendor.orientation", 0);
        ScreenRotationListPreference.setValue(String.valueOf(currentRotation));
        
        updateRotationPreferenceDescription(ScreenRotationListPreference,currentRotation);
    }

    @Override
    public boolean onPreferenceChange(Preference preference, Object newValue) {
                                            Log.e(TAG, "Forlinx::::: onPreferenceChange() start0");
        try {
            int value = Integer.parseInt((String) newValue);
            String valueString = String.valueOf(value);

            SystemProperties.set("persist.vendor.orientation", valueString);
            updateRotationPreferenceDescription((ScreenRotationListPreference) preference, value);
            // of inactivitydevice
            Runtime.getRuntime().exec("sync");
            Runtime.getRuntime().exec("reboot");
            } catch (NumberFormatException e) {
                Log.e(TAG, "could not persist screen rotation setting", e);
            } catch (IOException e) {
                Log.e(TAG, "error executing sync or reboot command", e);
            }
        return true;
    }

    public static CharSequence getRotationDescription(
            long currentRotation, CharSequence[] entries, CharSequence[] values) {
        if (currentRotation < 0 || entries == null || values == null
                || values.length != entries.length) {
            return null;
        }

        for (int i = 0; i < values.length; i++) {
            long rotation = Long.parseLong(values[i].toString());
            if (currentRotation == rotation) {
                return entries[i];
            }
        }
        return null;
    }

    private void updateRotationPreferenceDescription(ScreenRotationListPreference preference,
            long currentRotation) {
        final CharSequence[] entries = preference.getEntries();
        final CharSequence[] values = preference.getEntryValues();
        final String summary;
        final int index = (int)currentRotation / 90;
        String[] rotationEntries = mContext.getResources().getStringArray(R.array.dream_screen_rotation_entries);
        if (preference.isDisabledByAdmin()) {
            summary = mContext.getString(com.android.settings.R.string.disabled_by_policy_title);
        } else {
            if (0 == currentRotation || Integer.MAX_VALUE == currentRotation) {
                summary = preference.getContext().getResources().getStringArray(R.array.dream_screen_rotation_entries)[0];
            } else {
                final CharSequence screenRotationDescription = getRotationDescription(
                        currentRotation, entries, values);
                if (screenRotationDescription == null) {
                    summary = "";
                } else {
                    summary = screenRotationDescription.toString();
                }
            }
        }
        preference.setSummary(summary);
    }
}
```

#### Touch and Rotation

```diff
//// Rotate touch with the screen rotation patch
diff --git a/native/services/inputflinger/reader/mapper/TouchInputMapper.cpp b/native/services/inputflinger/reader/mapper/TouchInputMapper.cpp
index 99a572a5f..e0d77e192 100644
--- a/native/services/inputflinger/reader/mapper/TouchInputMapper.cpp
+++ b/native/services/inputflinger/reader/mapper/TouchInputMapper.cpp
@@ -22,6 +22,7 @@
 #include "CursorScrollAccumulator.h"
 #include "TouchButtonAccumulator.h"
 #include "TouchCursorInputMapperCommon.h"
+#include <cutils/properties.h>
 
 namespace android {
 
@@ -665,6 +666,11 @@ void TouchInputMapper::configureSurface(nsecs_t when, bool* outResetNeeded) {
     int32_t rawHeight = mRawPointerAxes.getRawHeight();
 
     bool viewportChanged = mViewport != *newViewport;
+    //added by forlinx
+    char rotationvalue[PROPERTY_VALUE_MAX] = "";
+    property_get("persist.vendor.orientation", rotationvalue, "0");
+    int rotation = atoi(rotationvalue);
+
     if (viewportChanged) {
         mViewport = *newViewport;
 
@@ -674,7 +680,33 @@ void TouchInputMapper::configureSurface(nsecs_t when, bool* outResetNeeded) {
             int32_t naturalPhysicalWidth, naturalPhysicalHeight;
             int32_t naturalPhysicalLeft, naturalPhysicalTop;
             int32_t naturalDeviceWidth, naturalDeviceHeight;
-            switch (mViewport.orientation) {
+
+            int currentrotation = DISPLAY_ORIENTATION_0;
+            switch (rotation) {
+                case 0:
+                    currentrotation = DISPLAY_ORIENTATION_0;
+                    break;
+                case 90:
+                    currentrotation = DISPLAY_ORIENTATION_90;
+                    break;
+                case 180:
+                    currentrotation = DISPLAY_ORIENTATION_180;
+                    break;
+                case 270:
+                    currentrotation = DISPLAY_ORIENTATION_270;
+                    break;
+                default:
+                    break;
+            }
+ 
+            if(currentrotation == DISPLAY_ORIENTATION_0 && mViewport.orientation != currentrotation){
+                    rotation = mViewport.orientation;
+            		    currentrotation = mViewport.orientation;
+            }
+
+                       // switch (mViewport.orientation) {
+            switch (currentrotation) {
+
                 case DISPLAY_ORIENTATION_90:
                     naturalLogicalWidth = mViewport.logicalBottom - mViewport.logicalTop;
                     naturalLogicalHeight = mViewport.logicalRight - mViewport.logicalLeft;
@@ -752,6 +784,25 @@ void TouchInputMapper::configureSurface(nsecs_t when, bool* outResetNeeded) {
         }
     }
 
+    //added by forlinx
+    ALOGI("Primary Display Orientation is set to rotation %2d.", rotation);
+    switch (rotation) {
+        case 0:
+            mSurfaceOrientation = DISPLAY_ORIENTATION_0;
+            break;
+        case 90:
+            mSurfaceOrientation = DISPLAY_ORIENTATION_90;
+            break;
+        case 180:
+            mSurfaceOrientation = DISPLAY_ORIENTATION_180;
+            break;
+        case 270:
+            mSurfaceOrientation = DISPLAY_ORIENTATION_270;
+            break;
+        default:
+            break;
+    }
+
     // If moving between pointer modes, need to reset some state.
     bool deviceModeChanged = mDeviceMode != oldDeviceMode;
     if (deviceModeChanged) {
@@ -3653,13 +3704,20 @@ void TouchInputMapper::rotateAndScale(float& x, float& y) {
 }
 
 bool TouchInputMapper::isPointInsideSurface(int32_t x, int32_t y) {
-    const float xScaled = (x - mRawPointerAxes.x.minValue) * mXScale;
-    const float yScaled = (y - mRawPointerAxes.y.minValue) * mYScale;
-
-    return x >= mRawPointerAxes.x.minValue && x <= mRawPointerAxes.x.maxValue &&
-            xScaled >= mSurfaceLeft && xScaled <= mSurfaceRight &&
-            y >= mRawPointerAxes.y.minValue && y <= mRawPointerAxes.y.maxValue &&
-            yScaled >= mSurfaceTop && yScaled <= mSurfaceBottom;
+    // const float xScaled = (x - mRawPointerAxes.x.minValue) * mXScale;
+    // const float yScaled = (y - mRawPointerAxes.y.minValue) * mYScale;
+
+    // return x >= mRawPointerAxes.x.minValue && x <= mRawPointerAxes.x.maxValue &&
+    //         xScaled >= mSurfaceLeft && xScaled <= mSurfaceRight &&
+    //         y >= mRawPointerAxes.y.minValue && y <= mRawPointerAxes.y.maxValue &&
+    //         yScaled >= mSurfaceTop && yScaled <= mSurfaceBottom;
+    //const float xScaled = (x - mRawPointerAxes.x.minValue) * mXScale;
+    //const float yScaled = (y - mRawPointerAxes.y.minValue) * mYScale;
+	//modify fix dual tp with sync display,second tp funtion is error
+	return x >= mRawPointerAxes.x.minValue && x <= mRawPointerAxes.x.maxValue 
+	//&& scaledX >= mPhysicalLeft && scaledX <= mPhysicalLeft + mPhysicalWidth
+	&& y >= mRawPointerAxes.y.minValue && y <= mRawPointerAxes.y.maxValue;
+	//&& scaledY >= mPhysicalTop && scaledY <= mPhysicalTop + mPhysicalHeight;
 }
 
 const TouchInputMapper::VirtualKey* TouchInputMapper::findVirtualKeyHit(int32_t x, int32_t y) {
//Screen rotationpatch
diff --git a/native/services/surfaceflinger/SurfaceFlinger.cpp b/native/services/surfaceflinger/SurfaceFlinger.cpp
old mode 100755
new mode 100644
index 0ca8fdbdb..96bbfa757
--- a/native/services/surfaceflinger/SurfaceFlinger.cpp
+++ b/native/services/surfaceflinger/SurfaceFlinger.cpp
@@ -2482,6 +2482,28 @@ void SurfaceFlinger::processDisplayHotplugEventsLocked() {
             continue;
         }
 
+        char rotationvalue[PROPERTY_VALUE_MAX] = "";
+        property_get("persist.vendor.orientation", rotationvalue, "0");
+        int rotation = atoi(rotationvalue);
+        ALOGI("Primary Display Orientation is set to rotation %2d.", rotation);
+        switch (rotation) {
+            case 0:
+                internalDisplayOrientation = ui::ROTATION_0;
+                break;
+            case 90:
+                internalDisplayOrientation = ui::ROTATION_90;
+                break;
+            case 180:
+                internalDisplayOrientation = ui::ROTATION_180;
+                break;
+            case 270:
+                internalDisplayOrientation = ui::ROTATION_270;
+                break;
+            default:
+                break;
+        }
+
         const DisplayId displayId = info->id;
         const auto it = mPhysicalDisplayTokens.find(displayId);
```

## 4. Registering the Option Class in Settings

```diff
diff --git a/apps/Settings/src/com/android/settings/DisplaySettings.java b/apps/Settings/src/com/android/settings/DisplaySettings.java
index 3492cf1d0..d5c96425e 100644
--- a/apps/Settings/src/com/android/settings/DisplaySettings.java
+++ b/apps/Settings/src/com/android/settings/DisplaySettings.java
@@ -32,6 +32,9 @@ import com.android.settings.display.ShowOperatorNamePreferenceController;
 import com.android.settings.display.TapToWakePreferenceController;
 import com.android.settings.display.ThemePreferenceController;
 import com.android.settings.display.TimeoutPreferenceController;
+import com.android.settings.display.ScreenRotationPreferenceController;
 import com.android.settings.display.VrDisplayPreferenceController;
 import com.android.settings.search.BaseSearchIndexProvider;
 import com.android.settingslib.core.AbstractPreferenceController;
@@ -46,6 +49,7 @@ public class DisplaySettings extends DashboardFragment {
     private static final String TAG = "DisplaySettings";

     private static final String KEY_SCREEN_TIMEOUT = "screen_timeout";
+    private static final String KEY_SCREEN_ROTATION = "screen_rotation";
     private static final String KET_HDMI_SETTINGS = "hdmi_settings";

     @Override
@@ -88,6 +92,7 @@ public class DisplaySettings extends DashboardFragment {
         controllers.add(new ScreenSaverPreferenceController(context));
         controllers.add(new TapToWakePreferenceController(context));
         controllers.add(new TimeoutPreferenceController(context, KEY_SCREEN_TIMEOUT));
+        controllers.add(new ScreenRotationPreferenceController(context, KEY_SCREEN_ROTATION));
         controllers.add(new VrDisplayPreferenceController(context));
         controllers.add(new ShowOperatorNamePreferenceController(context));
         controllers.add(new ThemePreferenceController(context));
```

## 5. Patch for Modifying the System Variable to Rotate the Screen

```diff
commit 1a0014d3f90650e18f45629e6f2448f9a2fafd1a
Author: huhj <huhj1996@163.com>
Date:   Tue Sep 12 14:33:58 2023 +0800

    // Android 11: Add the screen-rotation-angle UI

diff --git a/apps/Settings/res/values-zh-rCN/arrays.xml b/apps/Settings/res/values-zh-rCN/arrays.xml
index 811911b3d..2a14f66b4 100644
--- a/apps/Settings/res/values-zh-rCN/arrays.xml
+++ b/apps/Settings/res/values-zh-rCN/arrays.xml
@@ -38,6 +38,14 @@
     <item msgid="1955784331962974678">"10 minutes"</item>
     <item msgid="5578717731965793584">"30 minutes"</item>
   </string-array>
+    <!-- added by forlinx. -->
+  <string-array name="screen_rotate_entries">
+    <item>0</item>
+    <item>90</item>
+    <item>180</item>
+    <item>270</item>
+  </string-array>
+
   <string-array name="dream_timeout_entries">
     <item msgid="1999412608953538363">"Never"</item>
     <item msgid="5533979945668138276">"15 seconds"</item>
diff --git a/apps/Settings/res/values-zh-rCN/strings.xml b/apps/Settings/res/values-zh-rCN/strings.xml
index f93320c0a..5ed5e56cf 100644
--- a/apps/Settings/res/values-zh-rCN/strings.xml
+++ b/apps/Settings/res/values-zh-rCN/strings.xml
@@ -1253,6 +1253,10 @@
     <string name="screen_timeout" msgid="7709947617767439410">"Screen timeout"</string>
     <string name="screen_timeout_title" msgid="785134393520893049">"Turn off screen"</string>
     <string name="screen_timeout_summary" msgid="5558778019594643427">"After <xliff:g id="TIMEOUT_DESCRIPTION">%1$s</xliff:g> of inactivity"</string>
+    <!-- added by forlinx. -->
+    <string name="screen_rotate_title">Screen rotation</string>
+    <string name="screen_rotate_summary">Control the screen orientation</string>
+
     <string name="wallpaper_settings_title" msgid="5635129851136006383">"Wallpaper"</string>
     <string name="style_and_wallpaper_settings_title" msgid="7580575814098427579">"Styles and Wallpapers"</string>
     <string name="wallpaper_settings_summary_default" msgid="7569803705735001813">"Default"</string>
diff --git a/apps/Settings/res/values/arrays.xml b/apps/Settings/res/values/arrays.xml
index 035feed6e..9b3819b79 100644
--- a/apps/Settings/res/values/arrays.xml
+++ b/apps/Settings/res/values/arrays.xml
@@ -67,7 +67,22 @@
         <!-- Do not translate. -->
         <item>1800000</item>
     </string-array>
+    <!-- added by forlinx start. -->
+    <string-array name="screen_rotate_entries">
+        <item>0</item>
+        <item>90</item>
+        <item>180</item>
+        <item>270</item>
+    </string-array>
 
+    <string-array name="screen_rotate_values" translatable="false">
+        <item>0</item>
+        <item>90</item>
+        <item>180</item>
+        <item>270</item>
+    </string-array>
+    <!-- added by forlinx end. -->
+    
     <!-- Display settings.  The delay in inactivity before the dream is shown. These are shown in a list dialog. -->
     <string-array name="dream_timeout_entries">
         <item>Never</item>
diff --git a/apps/Settings/res/values/strings.xml b/apps/Settings/res/values/strings.xml
index cf7ef8c04..8da526507 100644
--- a/apps/Settings/res/values/strings.xml
+++ b/apps/Settings/res/values/strings.xml
@@ -2884,6 +2884,10 @@
     <string name="screen_timeout_title">Screen turns off</string>
     <!-- Sound & display settings screen, setting option summary to change screen timeout -->
     <string name="screen_timeout_summary">After <xliff:g id="timeout_description">%1$s</xliff:g> of inactivity</string>
+    <!-- added by forlinx. -->
+    <string name="screen_rotate_title">Screen rotate</string>
+    <string name="screen_rotate_summary">Control screen orientation</string>
+
     <!-- Wallpaper settings title [CHAR LIMIT=30] -->
     <string name="wallpaper_settings_title">Wallpaper</string>
     <!-- Styles & Wallpapers settings title [CHAR LIMIT=30] -->
diff --git a/apps/Settings/res/xml/display_settings.xml b/apps/Settings/res/xml/display_settings.xml
index 77ff24715..57dad1b44 100644
--- a/apps/Settings/res/xml/display_settings.xml
+++ b/apps/Settings/res/xml/display_settings.xml
@@ -84,6 +84,17 @@
         settings:keywords="@string/keywords_auto_rotate"
         settings:controller="com.android.settings.display.AutoRotatePreferenceController" />
 
+    <!-- added by forlinx start. -->
+    <ListPreference
+        android:key="screen_rotate"
+        android:title="@string/screen_rotate_title"
+        android:summary="@string/screen_rotate_summary"
+        android:persistent="false"
+        android:entries="@array/screen_rotate_entries"
+        android:entryValues="@array/screen_rotate_values"
+        />
+    <!-- added by forlinx end. -->
+    
     <Preference
         android:key="color_mode"
         android:title="@string/color_mode_title"
diff --git a/apps/Settings/src/com/android/settings/DisplaySettings.java b/apps/Settings/src/com/android/settings/DisplaySettings.java
index 3492cf1d0..67913a85c 100644
--- a/apps/Settings/src/com/android/settings/DisplaySettings.java
+++ b/apps/Settings/src/com/android/settings/DisplaySettings.java
@@ -33,6 +33,7 @@ import com.android.settings.display.TapToWakePreferenceController;
 import com.android.settings.display.ThemePreferenceController;
 import com.android.settings.display.TimeoutPreferenceController;
 import com.android.settings.display.VrDisplayPreferenceController;
+import com.android.settings.display.ScreenRotationPreferenceController;
 import com.android.settings.search.BaseSearchIndexProvider;
 import com.android.settingslib.core.AbstractPreferenceController;
 import com.android.settingslib.core.lifecycle.Lifecycle;
@@ -47,6 +48,7 @@ public class DisplaySettings extends DashboardFragment {
 
     private static final String KEY_SCREEN_TIMEOUT = "screen_timeout";
     private static final String KET_HDMI_SETTINGS = "hdmi_settings";
+    private static final String KEY_SCREEN_ROTATE = "screen_rotate";
 
     @Override
     public int getMetricsCategory() {
@@ -88,6 +90,7 @@ public class DisplaySettings extends DashboardFragment {
         controllers.add(new ScreenSaverPreferenceController(context));
         controllers.add(new TapToWakePreferenceController(context));
         controllers.add(new TimeoutPreferenceController(context, KEY_SCREEN_TIMEOUT));
+        controllers.add(new ScreenRotationPreferenceController(context, KEY_SCREEN_ROTATE));
         controllers.add(new VrDisplayPreferenceController(context));
         controllers.add(new ShowOperatorNamePreferenceController(context));
         controllers.add(new ThemePreferenceController(context));
diff --git a/apps/Settings/src/com/android/settings/display/ScreenRotationPreferenceController.java b/apps/Settings/src/com/android/settings/display/ScreenRotationPreferenceController.java
new file mode 100644
index 000000000..819f5036d
--- /dev/null
+++ b/apps/Settings/src/com/android/settings/display/ScreenRotationPreferenceController.java
@@ -0,0 +1,70 @@
+package com.android.settings.display;
+
+import android.content.Context;
+
+import android.provider.Settings;
+import android.view.Surface;
+
+import com.android.settings.core.PreferenceControllerMixin;
+import com.android.settingslib.core.AbstractPreferenceController;
+
+import androidx.preference.ListPreference;
+import androidx.preference.Preference;
+
+public class ScreenRotationPreferenceController extends AbstractPreferenceController implements
+        PreferenceControllerMixin, Preference.OnPreferenceChangeListener {
+    private static final String TAG = "ScreenRotationPreferenceController";
+
+    private final String mScreenRotationKey;
+
+    public ScreenRotationPreferenceController(Context context, String key) {
+        super(context);
+        mScreenRotationKey = key;
+        Settings.System.putInt(mContext.getContentResolver(), Settings.System.ACCELEROMETER_ROTATION, 0);
+    }
+
+    @Override
+    public boolean isAvailable() {
+        return true;
+    }
+
+    @Override
+    public String getPreferenceKey() {
+        return mScreenRotationKey;
+    }
+
+    @Override
+    public void updateState(Preference preference) {
+        ListPreference pref = (ListPreference) preference;
+        int index = Settings.System.getInt(mContext.getContentResolver(), Settings.System.USER_ROTATION, 0);
+        pref.setValueIndex(index);
+    }
+
+
+    @Override
+    public boolean onPreferenceChange(Preference preference, Object newValue) {
+        setScreenRotation(preference, (String) newValue);
+        return true;
+    }
+
+    private void setScreenRotation(Preference preference, String value) {
+        int rotation = Surface.ROTATION_0;
+        switch (value) {
+            case "0":
+                rotation = Surface.ROTATION_0;
+                break;
+            case "90":
+                rotation = Surface.ROTATION_90;
+                break;
+            case "180":
+                rotation = Surface.ROTATION_180;
+                break;
+            case "270":
+                rotation = Surface.ROTATION_270;
+                break;
+        }
+        Settings.System.putInt(mContext.getContentResolver(), Settings.System.USER_ROTATION, rotation);
+        preference.setSummary(value);
+    }
+
+}
```

## 6. Build and Verification

Build for method 1 (entries):

```shell
source build/envsetup.sh;lunch ok3568_r-userdebug;make Settings
out/target/product/ok3568_r/system_ext/priv-app/SettingsReplace Settings on the board
```

Build for method 2 (entries):

```shell
//full build
source build/envsetup.sh;lunch ok3568_r-userdebug;./build.sh -UKAup
```
