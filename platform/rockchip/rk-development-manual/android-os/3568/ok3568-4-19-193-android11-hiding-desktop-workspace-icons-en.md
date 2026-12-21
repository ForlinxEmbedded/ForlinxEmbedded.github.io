# OK3568 4.19.193 Android 11 Hiding Desktop Icons or Workspace Icons

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 16/07/2025 | V1.0 | Initial release |

## 1. Hiding Desktop Icons

### 1.1 Requirement
![Desktop icons](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-hiding-desktop-workspace-icons-en/1751943239768_d0bd5609_94fb_490b_b024_95d4ab8a226e.png)

Hide the four icons on the right and the gallery APK below (hide only, do not delete), as well as the Google search bar. To hide the Google search bar, refer to the following link:

[OK3568 4.19.193 Android 11 Removing the Default Google Search Bar from Launcher3](https://forlinx-book.yuque.com/rh74yu/rkword/e9288dd4dee4313fdae3012c4d085a4a)

### 1.2 Solution

```shell
yangcf@ade5babd7ef3:~/lzr/forlinx_origin/OK3568-android11-source/packages/apps/Launcher3/res/xml$ ls
backupscheme.xml  default_workspace_3x3.xml  default_workspace_4x4.xml  default_workspace_5x5.xml  device_profiles.xml  dynamic_resources.xml  folder_shapes.xml  launcher_preferences.xml
```

As can be seen from the figure above, the `default_workspace_5x5.xml` file is the home screen configuration file of the Android Launcher3 app (the figure above shows a 5x5 layout). It defines which app icons or shortcuts appear at which positions on the screen when Launcher3 is first launched. This file uses XML format and a custom `launcher` namespace.

Source path: `packages/apps/Launcher3/res/xml/default_workspace_5x5.xml`

```xml
......
<favorites ...>: Root element for Launcher3 favorites; launcher attributes define icons and shortcuts.<!-- XML comment describing the nearby launcher configuration. --><resolve ...>: Defines an application icon or shortcut by resolving a specific Intent and creating the matching icon.launcher:container="-101": Place this icon in the Hotseat area at the bottom of the screen. Negative container values distinguish the Hotseat from home-screen pages.Home-screen launcher-grid entry; adjust the screen and x/y coordinates to position the icon.    launcher:x="0"、launcher:x="1" etc.: ，x usehotseat。
    launcher:y="0":  indicates （have，with y as 0）。
Home-screen launcher-grid entry; adjust the screen and x/y coordinates to position the icon.    <favorite launcher:uri="...">:  intent URI，used forbootuse。
launcher:uri="#Intent;action=android.intent.action.DIAL;end": Launch the dialer.launcher:uri="tel:123": Launch the dialer and call 123.launcher:uri="#Intent;action=android.intent.action.MAIN;category=android.intent.category.APP_MESSAGING;end": Launch the Messaging application.launcher:uri="http://www.example.com/": Launch the browser and open www.example.com.launcher:uri="#Intent;action=android.media.action.STILL_IMAGE_CAMERA;end": Launch the camera application.launcher:uri="#Intent;action=android.intent.action.MAIN;category=android.intent.category.APP_GALLERY;end": Launch the Gallery application.launcher:uri="#Intent;action=android.intent.action.MAIN;category=android.intent.category.APP_MARKET;end": Launch the application store.      ......
```

So the solution is simple: just remove the descriptions of these APKs.

```diff
diff --git a/packages/apps/Launcher3/res/xml/default_workspace_3x3.xml b/packages/apps/Launcher3/res/xml/default_workspace_3x3.xml
index 31376e1d5e..9398deae9d 100644
--- a/packages/apps/Launcher3/res/xml/default_workspace_3x3.xml
+++ b/packages/apps/Launcher3/res/xml/default_workspace_3x3.xml
@@ -1,5 +1,5 @@
 <?xml version="1.0" encoding="utf-8"?>
-<!-- Copyright (C) 2015 The Android Open Source Project
+<!-- Copyright (C) 2009 The Android Open Source Project
 
      Licensed under the Apache License, Version 2.0 (the "License");
      you may not use this file except in compliance with the License.
@@ -16,56 +16,6 @@
 
 <favorites xmlns:launcher="http://schemas.android.com/apk/res-auto/com.android.launcher3">
 
-    <!-- Hotseat (We use the screen as the position of the item in the hotseat) -->
-    <!-- Messaging, [All Apps], Dialer -->
+    <!-- Remove all icons -->
 
-    <resolve
-        launcher:container="-101"
-        launcher:screen="0"
-        launcher:x="0"
-        launcher:y="0" >
-        <favorite launcher:uri="#Intent;action=android.intent.action.MAIN;category=android.intent.category.APP_MESSAGING;end" />
-        <favorite launcher:uri="sms:" />
-        <favorite launcher:uri="smsto:" />
-        <favorite launcher:uri="mms:" />
-        <favorite launcher:uri="mmsto:" />
-    </resolve>
-
-    <!-- All Apps -->
-
-    <resolve
-        launcher:container="-101"
-        launcher:screen="2"
-        launcher:x="2"
-        launcher:y="0" >
-        <favorite launcher:uri="#Intent;action=android.intent.action.DIAL;end" />
-        <favorite launcher:uri="tel:123" />
-        <favorite launcher:uri="#Intent;action=android.intent.action.CALL_BUTTON;end" />
-    </resolve>
-
-    <!-- Bottom row -->
-    <resolve
-        launcher:screen="0"
-        launcher:x="0"
-        launcher:y="-1" >
-        <favorite launcher:uri="#Intent;action=android.intent.action.MAIN;category=android.intent.category.APP_EMAIL;end" />
-        <favorite launcher:uri="mailto:" />
-    </resolve>
-
-    <resolve
-        launcher:screen="0"
-        launcher:x="1"
-        launcher:y="-1" >
-        <favorite launcher:uri="#Intent;action=android.intent.action.MAIN;category=android.intent.category.APP_GALLERY;end" />
-        <favorite launcher:uri="#Intent;type=images/*;end" />
-    </resolve>
-
-    <resolve
-        launcher:screen="0"
-        launcher:x="2"
-        launcher:y="-1" >
-        <favorite launcher:uri="#Intent;action=android.intent.action.MAIN;category=android.intent.category.APP_MARKET;end" />
-        <favorite launcher:uri="market://details?id=com.android.launcher" />
-    </resolve>
-
-</favorites>
+</favorites>
\ No newline at end of file
diff --git a/packages/apps/Launcher3/res/xml/default_workspace_4x4.xml b/packages/apps/Launcher3/res/xml/default_workspace_4x4.xml
index bf3c62c77d..9398deae9d 100644
--- a/packages/apps/Launcher3/res/xml/default_workspace_4x4.xml
+++ b/packages/apps/Launcher3/res/xml/default_workspace_4x4.xml
@@ -16,72 +16,6 @@
 
 <favorites xmlns:launcher="http://schemas.android.com/apk/res-auto/com.android.launcher3">
 
-    <!-- Hotseat (We use the screen as the position of the item in the hotseat) -->
-    <!-- Dialer, Messaging, Browser, Camera -->
-    <resolve
-        launcher:container="-101"
-        launcher:screen="0"
-        launcher:x="0"
-        launcher:y="0" >
-        <favorite launcher:uri="#Intent;action=android.intent.action.DIAL;end" />
-        <favorite launcher:uri="tel:123" />
-        <favorite launcher:uri="#Intent;action=android.intent.action.CALL_BUTTON;end" />
-    </resolve>
+    <!-- Remove all icons -->
 
-    <resolve
-        launcher:container="-101"
-        launcher:screen="1"
-        launcher:x="1"
-        launcher:y="0" >
-        <favorite launcher:uri="#Intent;action=android.intent.action.MAIN;category=android.intent.category.APP_MESSAGING;end" />
-        <favorite launcher:uri="sms:" />
-        <favorite launcher:uri="smsto:" />
-        <favorite launcher:uri="mms:" />
-        <favorite launcher:uri="mmsto:" />
-    </resolve>
-
-    <resolve
-        launcher:container="-101"
-        launcher:screen="2"
-        launcher:x="2"
-        launcher:y="0" >
-        <favorite
-            launcher:uri="#Intent;action=android.intent.action.MAIN;category=android.intent.category.APP_BROWSER;end" />
-        <favorite launcher:uri="http://www.example.com/" />
-    </resolve>
-
-    <resolve
-        launcher:container="-101"
-        launcher:screen="3"
-        launcher:x="3"
-        launcher:y="0" >
-        <favorite launcher:uri="#Intent;action=android.media.action.STILL_IMAGE_CAMERA;end" />
-        <favorite launcher:uri="#Intent;action=android.intent.action.CAMERA_BUTTON;end" />
-    </resolve>
-
-    <!-- Bottom row -->
-    <resolve
-        launcher:screen="0"
-        launcher:x="0"
-        launcher:y="-1" >
-        <favorite launcher:uri="#Intent;action=android.intent.action.MAIN;category=android.intent.category.APP_EMAIL;end" />
-        <favorite launcher:uri="mailto:" />
-    </resolve>
-
-    <resolve
-        launcher:screen="0"
-        launcher:x="1"
-        launcher:y="-1" >
-        <favorite launcher:uri="#Intent;action=android.intent.action.MAIN;category=android.intent.category.APP_GALLERY;end" />
-        <favorite launcher:uri="#Intent;type=images/*;end" />
-    </resolve>
-
-    <resolve
-        launcher:screen="0"
-        launcher:x="3"
-        launcher:y="-1" >
-        <favorite launcher:uri="#Intent;action=android.intent.action.MAIN;category=android.intent.category.APP_MARKET;end" />
-        <favorite launcher:uri="market://details?id=com.android.launcher" />
-    </resolve>
-
-</favorites>
+</favorites>
\ No newline at end of file
diff --git a/packages/apps/Launcher3/res/xml/default_workspace_5x5.xml b/packages/apps/Launcher3/res/xml/default_workspace_5x5.xml
index ccdde2ca80..9398deae9d 100644
--- a/packages/apps/Launcher3/res/xml/default_workspace_5x5.xml
+++ b/packages/apps/Launcher3/res/xml/default_workspace_5x5.xml
@@ -16,82 +16,6 @@
 
 <favorites xmlns:launcher="http://schemas.android.com/apk/res-auto/com.android.launcher3">
 
-    <!-- Hotseat (We use the screen as the position of the item in the hotseat) -->
-    <!-- Dialer, Messaging, [Maps/Music], Browser, Camera -->
-    <resolve
-        launcher:container="-101"
-        launcher:screen="0"
-        launcher:x="0"
-        launcher:y="0" >
-        <favorite launcher:uri="#Intent;action=android.intent.action.DIAL;end" />
-        <favorite launcher:uri="tel:123" />
-        <favorite launcher:uri="#Intent;action=android.intent.action.CALL_BUTTON;end" />
-    </resolve>
+    <!-- Remove all icons -->
 
-    <resolve
-        launcher:container="-101"
-        launcher:screen="1"
-        launcher:x="1"
-        launcher:y="0" >
-        <favorite launcher:uri="#Intent;action=android.intent.action.MAIN;category=android.intent.category.APP_MESSAGING;end" />
-        <favorite launcher:uri="sms:" />
-        <favorite launcher:uri="smsto:" />
-        <favorite launcher:uri="mms:" />
-        <favorite launcher:uri="mmsto:" />
-    </resolve>
-
-    <resolve
-        launcher:container="-101"
-        launcher:screen="2"
-        launcher:x="2"
-        launcher:y="0" >
-        <favorite launcher:uri="#Intent;action=android.intent.action.MAIN;category=android.intent.category.APP_MAPS;end" />
-        <favorite launcher:uri="#Intent;action=android.intent.action.MAIN;category=android.intent.category.APP_MUSIC;end" />
-    </resolve>
-
-    <resolve
-        launcher:container="-101"
-        launcher:screen="3"
-        launcher:x="3"
-        launcher:y="0" >
-        <favorite
-            launcher:uri="#Intent;action=android.intent.action.MAIN;category=android.intent.category.APP_BROWSER;end" />
-        <favorite launcher:uri="http://www.example.com/" />
-    </resolve>
-
-    <resolve
-        launcher:container="-101"
-        launcher:screen="4"
-        launcher:x="4"
-        launcher:y="0" >
-        <favorite launcher:uri="#Intent;action=android.media.action.STILL_IMAGE_CAMERA;end" />
-        <favorite launcher:uri="#Intent;action=android.intent.action.CAMERA_BUTTON;end" />
-    </resolve>
-
-    <!-- Bottom row -->
-    <resolve
-        launcher:screen="0"
-        launcher:x="0"
-        launcher:y="-1" >
-	    <favorite launcher:uri="#Intent;action=android.intent.action.MAIN;category=android.intent.category.APP_EMAIL;end" />
-	    <favorite launcher:uri="mailto:" />
-
-    </resolve>
-
-    <resolve
-        launcher:screen="0"
-        launcher:x="1"
-        launcher:y="-1" >
-	    <favorite launcher:uri="#Intent;action=android.intent.action.MAIN;category=android.intent.category.APP_GALLERY;end" />
-	    <favorite launcher:uri="#Intent;type=images/*;end" />
-
-    </resolve>
-
-    <resolve
-        launcher:screen="0"
-        launcher:x="4"
-        launcher:y="-1" >
-        <favorite launcher:uri="#Intent;action=android.intent.action.MAIN;category=android.intent.category.APP_MARKET;end" />
-        <favorite launcher:uri="market://details?id=com.android.launcher" />
-    </resolve>
-</favorites>
+</favorites>
\ No newline at end of file
```

### 1.3 Building and Result

Building Launcher3 alone and verifying fails; a full build is required for verification.

The result is as follows:
![Result](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-hiding-desktop-workspace-icons-en/1751943374864_63f51ec9_4cd2_403c_a698_06b054d6bdec.png)

## 2. Hiding Workspace Icons

### 2.1 Requirement

Hide some of the APKs in the red boxes in the figure.
![Workspace icons](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-hiding-desktop-workspace-icons-en/1751943395613_24bf49a0_e66a_405c_af84_f00791414d3b.png)

### 2.2 Solution

Source path: `packages/apps/Launcher3/src/com/android/launcher3/AppFilter.java`

```diff
diff --git a/packages/apps/Launcher3/src/com/android/launcher3/AppFilter.java b/packages/apps/Launcher3/src/com/android/launcher3/AppFilter.java
index fde482e7c4..73b9755411 100644
--- a/packages/apps/Launcher3/src/com/android/launcher3/AppFilter.java
+++ b/packages/apps/Launcher3/src/com/android/launcher3/AppFilter.java
@@ -2,13 +2,16 @@ package com.android.launcher3;

 import android.content.ComponentName;
 import android.content.Context;
-
+import android.util.Log;
 import com.android.launcher3.util.ResourceBasedOverride;

 public class AppFilter implements ResourceBasedOverride {
     private static boolean mIsEinkProduct = Utilities.isEinkProduct();
     private final String[] EINK_BLACKLIST = new String[] {
         "org.chromium.webview_shell",
         //notrequiredWrite the package names here
+        "android.rk.RockVideoPlayer",
+        "acr.browser.barebones",
+        "com.android.music",
     };

     public static AppFilter newInstance(Context context) {
@@ -16,11 +19,15 @@ public class AppFilter implements ResourceBasedOverride {
     }

     public boolean shouldShowApp(ComponentName app) {
-        if (null != app && mIsEinkProduct) {
+        if (null != app) {
             String packageName = app.getPackageName();
             String className = app.getClassName();
             for (String temp : EINK_BLACKLIST) {
                 if (temp.equals(packageName)) {
                     return false;
                 }
             }
```
