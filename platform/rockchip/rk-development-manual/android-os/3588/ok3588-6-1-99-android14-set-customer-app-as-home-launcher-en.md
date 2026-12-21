# OK3588 6.1.99 Android 14 Setting a Customer App as the HOME App with Multiple Launchers

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 09/02/2026 | V1.0 | Initial release |

## Overview

This guide provides a method to set an app as the HOME app when multiple launchers are present.

## 1. Requirement

The customer wants to designate their own app as the HOME app while keeping Launcher3.

## 2. Patch

Before resolving the home activity, set the HOME app to the customer's APK. If it cannot be found, set it to Launcher3.

Here, set `defaultLauncher` to the package name of the customer's HOME app.

```diff
diff --git a/frameworks/base/services/core/java/com/android/server/wm/RootWindowContainer.java b/frameworks/base/services/core/java/com/android/server/wm/RootWindowContainer.java
index f3dd99fa3d..30f17bac0f 100644
--- a/frameworks/base/services/core/java/com/android/server/wm/RootWindowContainer.java
+++ b/frameworks/base/services/core/java/com/android/server/wm/RootWindowContainer.java
@@ -107,8 +107,10 @@ import android.app.WindowConfiguration;
 import android.content.ComponentName;
 import android.content.Context;
 import android.content.Intent;
+import android.content.IntentFilter;
 import android.content.pm.ActivityInfo;
 import android.content.pm.ApplicationInfo;
+import android.content.pm.PackageManager;
 import android.content.pm.ResolveInfo;
 import android.content.res.Configuration;
 import android.content.res.Resources;
@@ -1535,6 +1537,11 @@ class RootWindowContainer extends WindowContainer<DisplayContent>
                     : getDefaultTaskDisplayArea();
         }

+        if (taskDisplayArea == getDefaultTaskDisplayArea()) {
+            ensureDefaultLauncherSet();
+        }
+
         Intent homeIntent = null;
         ActivityInfo aInfo = null;
         if (taskDisplayArea == getDefaultTaskDisplayArea()) {
@@ -1753,6 +1760,61 @@ class RootWindowContainer extends WindowContainer<DisplayContent>
         return true;
     }

+    private void ensureDefaultLauncherSet() {
+        final PackageManager pm = mService.mContext.getPackageManager();
+
+        Intent homeIntent = new Intent();
+        homeIntent.addCategory(Intent.CATEGORY_HOME);
+        homeIntent.setAction(Intent.ACTION_MAIN);
+        homeIntent.addCategory(Intent.CATEGORY_DEFAULT);
+
+        ResolveInfo info = pm.resolveActivity(homeIntent, PackageManager.MATCH_DEFAULT_ONLY);
+        if (info == null || info.activityInfo == null) {
+            Slog.w(TAG, "ensureDefaultLauncherSet: Cannot resolve HOME activity");
+            return;
+        }
+
+        String currentPackage = info.activityInfo.packageName;
+        Slog.d(TAG, "ensureDefaultLauncherSet: current default launcher package = " + currentPackage);
+
+        if ("com.android.launcher3".equals(currentPackage) || "android".equals(currentPackage)) {
+            Slog.d(TAG, "ensureDefaultLauncherSet: Setting com.android.js.webview as default launcher");
+						 //Add the package name here
+            ComponentName defaultLauncher = new ComponentName("com.android.xxx.xxxx",
+                    "com.android.xxx.xxxx.MainActivity");
+            ArrayList<ResolveInfo> homeActivities = new ArrayList<ResolveInfo>();
+            ComponentName currentDefaultHome = pm.getHomeActivities(homeActivities);
+
+            if (homeActivities.isEmpty()) {
+                Slog.w(TAG, "ensureDefaultLauncherSet: No home activities found");
+                return;
+            }
+
+            ComponentName[] homeComponentSet = new ComponentName[homeActivities.size()];
+            for (int i = 0; i < homeActivities.size(); i++) {
+                final ResolveInfo candidate = homeActivities.get(i);
+                Slog.d(TAG, "ensureDefaultLauncherSet: homeActivity candidate = " + candidate);
+                final ActivityInfo activityInfo = candidate.activityInfo;
+                ComponentName activityName = new ComponentName(activityInfo.packageName, activityInfo.name);
+                homeComponentSet[i] = activityName;
+            }
+
+            IntentFilter homeFilter = new IntentFilter(Intent.ACTION_MAIN);
+            homeFilter.addCategory(Intent.CATEGORY_HOME);
+            homeFilter.addCategory(Intent.CATEGORY_DEFAULT);
+
+            pm.replacePreferredActivity(homeFilter, IntentFilter.MATCH_CATEGORY_EMPTY,
+                    homeComponentSet, defaultLauncher);
+
+            Slog.i(TAG, "ensureDefaultLauncherSet: Successfully set default launcher to com.android.js.webview");
+        }
+    }
+
     /**
      * Check if home activity start should be allowed on a display.
      *

```
