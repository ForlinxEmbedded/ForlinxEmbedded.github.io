# OK3568 Android 11 Changing the Default Keyboard Input Method Language

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 15/07/2026 | V1.0 | Initial release |

## Overview

This guide describes how to change the default keyboard input method language on OK3568 Android 11. It applies to the OK3568 Android 11 R6 materials. Other platforms can use it as a reference, but differences exist between platforms, so customers need to adapt the steps to their own use.

## Requirement Background

A user needs to modify the Android 11 system so that the keyboard input method language defaults to French after power-on, while the system language remains unchanged.

## 1. Modification Method

There are two changes:

1. Modify the Settings app source code `DatabaseHelper.java` to enable the French setting. The number `843948332` equals hexadecimal `0x324da12c`, which is the French `subtypeId` in `method.xml`.
2. Modify the language order in `method.xml` to put French first (sometimes this is not needed).

```diff
diff --git a/frameworks/base/packages/SettingsProvider/src/com/android/providers/settings/DatabaseHelper.java b/frameworks/base/packages/SettingsProvider/src/com/android/providers/settings/DatabaseHelper.java
index cdbce8ac8d..ad95e5ac92 100644
--- a/frameworks/base/packages/SettingsProvider/src/com/android/providers/settings/DatabaseHelper.java
+++ b/frameworks/base/packages/SettingsProvider/src/com/android/providers/settings/DatabaseHelper.java
@@ -2404,6 +2404,11 @@ class DatabaseHelper extends SQLiteOpenHelper {
             loadIntegerSetting(stmt, Settings.Secure.SLEEP_TIMEOUT,
                     R.integer.def_sleep_timeout);
 
+            loadSetting(stmt, Settings.Secure.DEFAULT_INPUT_METHOD,
+                    "com.android.inputmethod.latin/.LatinIME");
+
+            loadSetting(stmt, Settings.Secure.SELECTED_INPUT_METHOD_SUBTYPE, 843948332);
+
+            loadSetting(stmt, Settings.Secure.ENABLED_INPUT_METHODS,
+                    "com.android.inputmethod.latin/.LatinIME;843948332");
             /*
              * IMPORTANT: Do not add any more upgrade steps here as the global,
              * secure, and system settings are no longer stored in a database
diff --git a/packages/inputmethods/LatinIME/java/res/xml/method.xml b/packages/inputmethods/LatinIME/java/res/xml/method.xml
index 3ab2543071..303e8a1e49 100644
--- a/packages/inputmethods/LatinIME/java/res/xml/method.xml
+++ b/packages/inputmethods/LatinIME/java/res/xml/method.xml
@@ -116,6 +116,15 @@
         android:settingsActivity="com.android.inputmethod.latin.settings.SettingsActivity"
         android:isDefault="@bool/im_is_default"
         android:supportsSwitchingToNextInputMethod="true">
+    <subtype android:icon="@drawable/ic_ime_switcher_dark"
+            android:label="@string/subtype_generic"
+            android:subtypeId="0x324da12c"
+            android:imeSubtypeLocale="fr"
+            android:languageTag="fr"
+            android:imeSubtypeMode="keyboard"
+            android:imeSubtypeExtraValue="AsciiCapable,SupportTouchPositionCorrection,EmojiCapable"
+            android:isAsciiCapable="true"
+    />
     <subtype android:icon="@drawable/ic_ime_switcher_dark"
             android:label="@string/subtype_en_US"
             android:subtypeId="0xc9194f98"
@@ -318,15 +327,6 @@
             android:imeSubtypeExtraValue="AsciiCapable,SupportTouchPositionCorrection,EmojiCapable"
             android:isAsciiCapable="true"
     />
-    <subtype android:icon="@drawable/ic_ime_switcher_dark"
-            android:label="@string/subtype_generic"
-            android:subtypeId="0x324da12c"
-            android:imeSubtypeLocale="fr"
-            android:languageTag="fr"
-            android:imeSubtypeMode="keyboard"
-            android:imeSubtypeExtraValue="AsciiCapable,SupportTouchPositionCorrection,EmojiCapable"
-            android:isAsciiCapable="true"
-    />
     <subtype android:icon="@drawable/ic_ime_switcher_dark"
             android:label="@string/subtype_generic"
             android:subtypeId="0xeadbb691"

```

## 2. Verification Result
![Verification result](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-android11-changing-default-keyboard-input-language-en/1791598012359_3fc3edcc_7edb_4ffe_807c_bb315261ecd8.png)
