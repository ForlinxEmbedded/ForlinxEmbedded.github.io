# OK3568 4.19.206 Android 11 Setting an App as the Launcher

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

Requirement: the app itself needs to add the launcher attribute in the manifest.

## 1. Obtaining the App Package Name and Component Name and Setting the Launcher

Source path: `framework/base/core/java/com/android/internal/app/ResolverActivity.java`

```diff
diff --git a/base/core/java/com/android/internal/app/ResolverActivity.java b/base/core/java/com/android/internal/app/ResolverActivity.java
index fadc15912..b54392a90 100644
--- a/base/core/java/com/android/internal/app/ResolverActivity.java
+++ b/base/core/java/com/android/internal/app/ResolverActivity.java
@@ -100,6 +100,7 @@ import java.util.Iterator;
 import java.util.List;
 import java.util.Objects;
 import java.util.Set;
+import android.os.SystemProperties;
 
 
 /**
@@ -139,7 +140,7 @@ public class ResolverActivity extends Activity implements
     protected int mLaunchedFromUid;
 
     private static final String TAG = "ResolverActivity";
-    private static final boolean DEBUG = false;
+    private static final boolean DEBUG = true;
     private static final String LAST_SHOWN_TAB_KEY = "last_shown_tab_key";
 
     private boolean mRegistered;
@@ -381,6 +382,19 @@ public class ResolverActivity extends Activity implements
         boolean filterLastUsed = mSupportsAlwaysUseOption && !isVoiceInteraction()
                 && !shouldShowTabs();
         mMultiProfilePagerAdapter = createMultiProfilePagerAdapter(initialIntents, rList, filterLastUsed);
+        // String launcherPackagename = SystemProperties.get("persist.kte.laucher.package");
+        // String launcherActivityname = SystemProperties.get("persist.kte.laucher.activity");
+        // Set launcherPackagename and launcherActivityname to the package name and component name of the launcher app
+        String launcherPackagename = "com.forlinx.test";
+        String launcherActivityname = "com.forlinx.test.MainActivity";
+        if(launcherPackagename != null && launcherPackagename.length()>0 &&launcherActivityname != null && launcherActivityname.length()>0){
+            if(mResolvingHome){
+                setDefaultLauncher(launcherPackagename,launcherActivityname);
+                finish();
+                return;
+            }
+        }
+
         if (configureContentView()) {
             return;
         }
@@ -471,6 +485,36 @@ public class ResolverActivity extends Activity implements
                 /* workProfileUserHandle= */ null);
     }
 
+    private void setDefaultLauncher(String defPackageName,String defClassName) {
+            try {
+                final PackageManager pm = getPackageManager();
+                Log.e("deflauncher", "deflauncher : PackageName = " +defPackageName + " ClassName = " + defClassName);
+                IntentFilter filter = new IntentFilter();
+                filter.addAction("android.intent.action.MAIN");
+                filter.addCategory("android.intent.category.HOME");
+                filter.addCategory("android.intent.category.DEFAULT");
+    
+                Intent intent = new Intent(Intent.ACTION_MAIN);
+                intent.addCategory(Intent.CATEGORY_HOME);
+                List<ResolveInfo> list = new ArrayList<ResolveInfo>();
+                list = pm.queryIntentActivities(intent, 0);
+                final int N = list.size();
+                ComponentName[] set = new ComponentName[N];
+                int bestMatch = 0;
+                for (int i = 0; i < N; i++) {
+                    ResolveInfo r = list.get(i);
+                    Log.e("deflauncher", "deflauncher : r.activityInfo.packageName = " +r.activityInfo.packageName + " r.activityInfo.name = " + r.activityInfo.name);
+                    set[i] = new ComponentName(r.activityInfo.packageName,
+                            r.activityInfo.name);
+                    if (r.match > bestMatch) bestMatch = r.match;
+                }
+                ComponentName preActivity = new ComponentName(defPackageName, defClassName);
+                pm.addPreferredActivity(filter, bestMatch, set, preActivity);
+            } catch (Exception e) {
+                e.printStackTrace();
+            }
+        }
```

## 2. Removing the Wallpaper App

You can add the following patch if you want to remove the wallpaper app.

```diff
diff --git a/make/target/product/handheld_system_ext.mk b/make/target/product/handheld_system_ext.mk
index d935fbf..0c45bab 100644
--- a/make/target/product/handheld_system_ext.mk
+++ b/make/target/product/handheld_system_ext.mk
@@ -22,9 +22,7 @@ $(call inherit-product, $(SRC_TARGET_DIR)/product/media_system_ext.mk)

 # /system_ext packages
 PRODUCT_PACKAGES += \
-    Launcher3QuickStep \
     Provision \
     Settings \
     StorageManager \
     WallpaperCropper \

```
