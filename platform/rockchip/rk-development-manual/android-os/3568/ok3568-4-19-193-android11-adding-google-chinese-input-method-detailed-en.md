# OK3568 4.19.193 Android 11 Removing the Built-In Input Method and Adding the Google Chinese Input Method

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 08/01/2026 | V1.0 | Initial release |

## Overview

This guide describes how to remove the built-in input method and add the Google Chinese input method.

## 1. Changing the Current Input Method

Source path: `build/make/target/product/handheld_product.mk`

```diff
@@ -28,7 +28,6 @@ PRODUCT_PACKAGES += \
     Contacts \
     DeskClock \
     Gallery2 \
-    LatinIME \
+    PinyinIME \
     Music \
     OneTimeInitializer \
     preinstalled-packages-platform-handheld-product.xml \
```

## 2. Preinstalling the Google Input Method

Modify the `Android.mk` in the `PinyinIME` module under `vendor` as shown below. Here, `LOCAL_CERTIFICATE` uses `platform` because PinyinIME uses RK's own signature. For a third-party input method, use its own signature (`LOCAL_CERTIFICATE := `); otherwise, access to the app database may fail.

Modify `Android.mk` as follows:

Source path: `OK3568-android11-source/vendor/rockchip/common/apps/PinyinIME`

```makefile
###############################################################################
# PinyinIME
LOCAL_PATH := $(call my-dir)

include $(CLEAR_VARS)
LOCAL_MULTILIB := 32
LOCAL_MODULE := PinyinIME
LOCAL_MODULE_CLASS := APPS
LOCAL_MODULE_TAGS := optional
LOCAL_BUILT_MODULE_STEM := package.apk
LOCAL_MODULE_SUFFIX := $(COMMON_ANDROID_PACKAGE_SUFFIX)
LOCAL_CERTIFICATE := platform
LOCAL_SRC_FILES := $(LOCAL_MODULE).apk
LOCAL_PREBUILT_JNI_LIBS := \
    lib/arm/libjni_pinyinime.so
include $(BUILD_PREBUILT)
```

## 3. Setting the Default Input Method in the System to Google Input Method

You need to obtain the input method's package name in advance: run `adb install` first, then enter the following on the command line:

```powershell
ok3568_r:/ # ime list -s
com.google.android.inputmethod.pinyin/.PinyinIME
```

After obtaining the package name, assign it to the following database constants:

- `base/packages/SettingsProvider/res/values/defaults.xml`
- `base/packages/SettingsProvider/src/com/android/providers/settings/DatabaseHelper.java`

```diff
diff --git a/base/packages/SettingsProvider/res/values/defaults.xml b/base/packages/SettingsProvider/res/values/defaults.xml
index 761d8bcbe..27c5eac2b 100644
--- a/base/packages/SettingsProvider/res/values/defaults.xml
+++ b/base/packages/SettingsProvider/res/values/defaults.xml
@@ -246,4 +246,9 @@
​
     <!-- should show the screenshot button default -->
     <integer name="def_screenshot_button_show">0</integer>
+
+     <string name="def_input_method" translatable ="false">com.google.android.inputmethod.pinyin/.PinyinIME</string>
+
+     <string name="def_enable_input_methods" translatable="false">com.google.android.inputmethod.pinyin/.PinyinIME</string>
+
 </resources>
diff --git a/base/packages/SettingsProvider/src/com/android/providers/settings/DatabaseHelper.java b/base/packages/SettingsProvide
r/src/com/android/providers/settings/DatabaseHelper.java
index 0a224ea61..c15afd5ba 100644
--- a/base/packages/SettingsProvider/src/com/android/providers/settings/DatabaseHelper.java
+++ b/base/packages/SettingsProvider/src/com/android/providers/settings/DatabaseHelper.java
@@ -2400,7 +2400,9 @@ class DatabaseHelper extends SQLiteOpenHelper {
​
             loadIntegerSetting(stmt, Settings.Secure.SLEEP_TIMEOUT,
                     R.integer.def_sleep_timeout);
-
+            //added by forlinx
+            loadStringSetting(stmt,Settings.Secure.ENABLED_INPUT_METHODS,R.string.def_enable_input_methods);
+            loadStringSetting(stmt,Settings.Secure.DEFAULT_INPUT_METHOD,R.string.def_input_method);
             /*
              * IMPORTANT: Do not add any more upgrade steps here as the global,
              * secure, and system settings are no longer stored in a database
```

Rebuild.

## 4. Setting the Default Permissions of the Input Method

Source path: `frameworks/base/services/core/java/com/android/server/pm/permission/DefaultPermissionGrantPolicy.java`

```diff
--- a/base/services/core/java/com/android/server/pm/permission/DefaultPermissionGrantPolicy.java
+++ b/base/services/core/java/com/android/server/pm/permission/DefaultPermissionGrantPolicy.java
@@ -527,6 +527,8 @@ public final class DefaultPermissionGrantPolicy {
         String[] calendarSyncAdapterPackages = (syncAdapterPackagesProvider != null) ?
                 syncAdapterPackagesProvider.getPackages(CalendarContract.AUTHORITY, userId) : null;

+        grantPermissionsToPackage(pm, "com.google.android.inputmethod", userId, false, true, ALWAYS_LOCATION_PERMISSIONS,STORAGE_PERMISSIONS,PHONE_PERMISSIONS,MICROPHONE_PERMISSIONS,CONTACTS_PERMISSIONS);
+
         // Installer
         grantSystemFixedPermissionsToSystemPackage(pm,
                 ArrayUtils.firstOrNull(getKnownPackages(
```

## 5. Problems Encountered

### 5.1 Preinstalling Another Google Input Method with the Same Method Crashes on Opening

When preinstalling another Google input method (`com.google.android.inputmethod.pinyin/.PinyinIME`) with the same method, opening it crashes immediately with the following error:

```verilog
AndroidRuntime: java.lang.RuntimeException: Unable to create application com.google.android.apps.inputmethod.pinyin.PinyinApp: java.lang.SecurityException: Failed to find provider com.android.contacts for user 0; expected to find a valid ContentProvider for this authority
```

Cause: the APK's library version is incorrect. Download an `armeabiv7a` library version (both 32-bit and 64-bit can run it).

### 5.2 How to Obtain the Related Libraries and OAT Files If Only the APK Is Available

```powershell
# First install the APK via ADB
adb install GooglePY.apk

# Use the ime command to get the package name of the input method
ok3568_r:/ # ime list -s
com.google.android.inputmethod.pinyin/.PinyinIME

# Then use the pm path command to locate the libraries and oat files associated with this package
ok3568_r:/ # pm path com.google.android.inputmethod.pinyin
```
