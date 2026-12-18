# OK3588 5.10.66 Android 12 Disabling the App Drawer

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 23/09/2025 | V1.0 | Initial release |

## Overview

This guide describes how to disable the app drawer on the OK3588 Android system and store all apps on the desktop.

## 1. Requirement

Android 12 has two desktop layers by default. The first layer is the desktop shown after boot, displaying only 4 apps by default, with the rest stored in the app drawer. The customer wants to store all apps on the desktop and disable the app drawer.

## 2. Modification Method

Files designed:

```bash
packages/apps/Launcher3/src/com/android/launcher3/LauncherAppState.java
packages/apps/Launcher3/quickstep/src/com/android/launcher3/uioverrides/touchcontrollers/PortraitStatesTouchController.java
packages/apps/Launcher3/src/com/android/launcher3/model/AddWorkspaceItemsTask.java
packages/apps/Launcher3/src/com/android/launcher3/model/BaseModelUpdateTask.java
packages/apps/Launcher3/src/com/android/launcher3/model/ItemInstallQueue.java
packages/apps/Launcher3/src/com/android/launcher3/model/LoaderTask.java
packages/apps/Launcher3/src/com/android/launcher3/model/PackageUpdatedTask.java
```

### 2.1 Adding a Global Switch

Define a method and dynamically control the app drawer switch by changing its return value.

```bash
diff --git a/packages/apps/Launcher3/src/com/android/launcher3/LauncherAppState.java b/packages/apps/Launcher3/src/com/android/launcher3/LauncherAppState.java
index 10023b43d9..16744f9573 100644
--- a/packages/apps/Launcher3/src/com/android/launcher3/LauncherAppState.java
+++ b/packages/apps/Launcher3/src/com/android/launcher3/LauncherAppState.java
@@ -78,6 +78,10 @@ public class LauncherAppState implements SafeCloseable {
         return mContext;
     }
 
+    public static boolean isDisableAllApps() {
+        return true;
+    }
+
     public LauncherAppState(Context context) {
         this(context, LauncherFiles.APP_ICONS_DB);
         Log.v(Launcher.TAG, "LauncherAppState initiated");
```

### 2.2 Disabling the App Drawer

The app drawer is opened by swiping up on the desktop.

When `isDisableAllApps` returns `true`, execute `return false` to skip the subsequent touch method that opens the app drawer.

```bash
diff --git a/packages/apps/Launcher3/quickstep/src/com/android/launcher3/uioverrides/touchcontrollers/PortraitStatesTouchController.java b/packages/apps/Launcher3/quickstep/src/com/android/launcher3/uioverrides/touchcontrollers/PortraitStatesTouchController.java
index 59ade49761..3313c63b69 100644
--- a/packages/apps/Launcher3/quickstep/src/com/android/launcher3/uioverrides/touchcontrollers/PortraitStatesTouchController.java
+++ b/packages/apps/Launcher3/quickstep/src/com/android/launcher3/uioverrides/touchcontrollers/PortraitStatesTouchController.java
@@ -41,6 +41,7 @@ import com.android.quickstep.SystemUiProxy;
 import com.android.quickstep.util.LayoutUtils;
 import com.android.quickstep.views.RecentsView;
 import com.android.systemui.shared.system.InteractionJankMonitorWrapper;
+import com.android.launcher3.LauncherAppState;
 
 /**
  * Touch controller for handling various state transitions in portrait UI.
@@ -78,6 +79,11 @@ public class PortraitStatesTouchController extends AbstractStateChangeTouchContr
 
     @Override
     protected boolean canInterceptTouch(MotionEvent ev) {
+         //cczheng add 
+        if (LauncherAppState.isDisableAllApps()){
+            android.util.Log.e("Launcher3", "canInterceptTouch()");
+            return false;
+        }//end
         // If we are swiping to all apps instead of overview, allow it from anywhere.
        boolean interceptAnywhere = mLauncher.isInState(NORMAL);
        if (mCurrentAnimation != null) {
            AllAppsTransitionController allAppsController = mLauncher.getAllAppsController();
            if (ev.getY() >= allAppsController.getShiftRange() * allAppsController.getProgress()
                    || interceptAnywhere) {
                // If we are already animating from a previous state, we can intercept as long as
                // the touch is below the current all apps progress (to allow for double swipe).
                return true;
            }
            // Otherwise, don't intercept so they can scroll recents, dismiss a task, etc.
            return false;
        }
        if (mLauncher.isInState(ALL_APPS)) {
            // In all-apps only listen if the container cannot scroll itself
            if (!mLauncher.getAppsView().shouldContainerScroll(ev)) {
                return false;
            }
        } else if (mLauncher.isInState(OVERVIEW)) {
            if (!mOverviewPortraitStateTouchHelper.canInterceptTouch(ev)) {
                return false;
            }
        } else {
            // For non-normal states, only listen if the event originated below the hotseat height
            if (!interceptAnywhere && !isTouchOverHotseat(mLauncher, ev)) {
                return false;
            }
        }
        if (getTopOpenViewWithType(mLauncher, TYPE_ACCESSIBLE | TYPE_ALL_APPS_EDU) != null) {
            return false;
        }
        return true;
    }
```

### 2.3 Displaying Apps on the Desktop

Original logic: if the item to be added is a system app, skip it (`continue`) and move to the next app, i.e. do not add it to the workspace (desktop).

Modified logic: when `LauncherAppState.isDisableAllApps()` is `true` (i.e. single-layer mode is used), do not execute the skip statement, and continue the subsequent add operation so that the app is displayed on the desktop.

```bash
diff --git a/packages/apps/Launcher3/src/com/android/launcher3/model/AddWorkspaceItemsTask.java b/packages/apps/Launcher3/src/com/android/launcher3/model/AddWorkspaceItemsTask.java
index a13fa55dff..02a6df614c 100644
--- a/packages/apps/Launcher3/src/com/android/launcher3/model/AddWorkspaceItemsTask.java
+++ b/packages/apps/Launcher3/src/com/android/launcher3/model/AddWorkspaceItemsTask.java
@@ -86,9 +86,14 @@ public class AddWorkspaceItemsTask extends BaseModelUpdateTask {
                     }
 
                     // b/139663018 Short-circuit this logic if the icon is a system app
-                    if (PackageManagerHelper.isSystemApp(app.getContext(), item.getIntent())) {
-                        continue;
-                    }
+                    // if (PackageManagerHelper.isSystemApp(app.getContext(), item.getIntent())) {
+                    //     continue;
+                    // }
+                    if (!LauncherAppState.isDisableAllApps()) {
+                        if (PackageManagerHelper.isSystemApp(app.getContext(), item.getIntent())) {
+                            continue;
+                        }
+                    }//end
                 }
 
                 if (item.itemType == LauncherSettings.Favorites.ITEM_TYPE_APPLICATION) {
```

Define the `PendingInstallShortcutInfo` class as global.

```diff
diff --git a/packages/apps/Launcher3/src/com/android/launcher3/model/ItemInstallQueue.java b/packages/apps/Launcher3/src/com/android/launcher3/model/ItemInstallQueue.java
index 217f523e14..a1313441e7 100644
--- a/packages/apps/Launcher3/src/com/android/launcher3/model/ItemInstallQueue.java
+++ b/packages/apps/Launcher3/src/com/android/launcher3/model/ItemInstallQueue.java
@@ -230,7 +230,7 @@ public class ItemInstallQueue {
         MODEL_EXECUTOR.post(this::flushQueueInBackground);
     }
 
-    private static class PendingInstallShortcutInfo extends ItemInfo {
+    public static class PendingInstallShortcutInfo extends ItemInfo {
 
         final Intent intent;
```

In single-layer mode, call the `verifyApplications` function.

In this function, iterate over the apps of all users, convert them one by one to `PendingInstallShortcutInfo`, then call `mApp.getModel().addAndBindAddedWorkspaceItems(installQueue);` to place the app icons on the desktop.

```bash
diff --git a/packages/apps/Launcher3/src/com/android/launcher3/model/LoaderTask.java b/packages/apps/Launcher3/src/com/android/launcher3/model/LoaderTask.java
index 2a0f9a6f67..b5c7f30a6e 100644
--- a/packages/apps/Launcher3/src/com/android/launcher3/model/LoaderTask.java
+++ b/packages/apps/Launcher3/src/com/android/launcher3/model/LoaderTask.java
@@ -105,6 +105,7 @@ import java.util.List;
 import java.util.Map;
 import java.util.Set;
 import java.util.concurrent.CancellationException;
+import android.util.Pair;
 
 /**
  * Runnable for the thread that loads the contents of the launcher:
@@ -220,6 +221,10 @@ public class LoaderTask implements Runnable {
                 logASplit(logger, "sanitizeData");
             }
 
+            if (LauncherAppState.isDisableAllApps()) {
+                android.util.Log.e("Launcher3", "verifyApplications()");
+                verifyApplications();
+            }
             verifyNotStopped();
             mResults.bindWorkspace(true /* incrementBindId */);
             logASplit(logger, "bindWorkspace");
@@ -327,6 +332,30 @@ public class LoaderTask implements Runnable {
         TraceHelper.INSTANCE.endSection(traceToken);
     }
 
+private void verifyApplications() {
+        final Context context = mApp.getContext();
+       ArrayList<Pair<ItemInfo, Object>> installQueue = new ArrayList<>();
+        final List<UserHandle> profiles = mUserManager.getUserProfiles();
+        for (UserHandle user : profiles) {
+            final List<LauncherActivityInfo> apps = mLauncherApps.getActivityList(null, user);
+         
+            ArrayList<ItemInstallQueue.PendingInstallShortcutInfo> added = new ArrayList<ItemInstallQueue.PendingInstallShortcutInfo>();
+            synchronized (this) {
+                for (LauncherActivityInfo app : apps) {
+                    ItemInstallQueue.PendingInstallShortcutInfo pendingInstallShortcutInfo
+                     = new ItemInstallQueue.PendingInstallShortcutInfo(app.getComponentName().getPackageName(), app.getUser());
+                    added.add(pendingInstallShortcutInfo);
+                    installQueue.add(pendingInstallShortcutInfo.getItemInfo(context));
+                    android.util.Log.d("Launcher3", "app pkg "+app.getComponentName().getPackageName());
+                }
+            }
+            if (!added.isEmpty()) {
+                android.util.Log.i("Launcher3", "installQueue.size "+installQueue.size());
+                mApp.getModel().addAndBindAddedWorkspaceItems(installQueue);
+            }
+        }
+    }
+
     public synchronized void stopLocked() {
         mStopped = true;
         this.notify();
```

### 2.4 Adding Newly Installed Apps to the Desktop

Comment out `return` to ensure the underlying function executes.

The underlying function updates the icons.

```bash
diff --git a/packages/apps/Launcher3/src/com/android/launcher3/model/BaseModelUpdateTask.java b/packages/apps/Launcher3/src/com/android/launcher3/model/BaseModelUpdateTask.java
index a3a471775c..387f5d8151 100644
--- a/packages/apps/Launcher3/src/com/android/launcher3/model/BaseModelUpdateTask.java
+++ b/packages/apps/Launcher3/src/com/android/launcher3/model/BaseModelUpdateTask.java
@@ -67,7 +67,7 @@ public abstract class BaseModelUpdateTask implements ModelUpdateTask {
                 Log.d(TAG, "Ignoring model task since loader is pending=" + this);
             }
             // Loader has not yet run.
-            return;
+            //return;
         }
         execute(mApp, mDataModel, mAllAppsList);
     }
```

The `updateToWorkSpace` function adds newly installed apps to the desktop.

```bash
diff --git a/packages/apps/Launcher3/src/com/android/launcher3/model/PackageUpdatedTask.java b/packages/apps/Launcher3/src/com/android/launcher3/model/PackageUpdatedTask.java
index 83fb3d1582..a4646b1dd0 100644
--- a/packages/apps/Launcher3/src/com/android/launcher3/model/PackageUpdatedTask.java
+++ b/packages/apps/Launcher3/src/com/android/launcher3/model/PackageUpdatedTask.java
@@ -58,6 +58,9 @@ import java.util.HashMap;
 import java.util.HashSet;
 import java.util.List;
 
+import android.util.Pair;
+import android.content.pm.LauncherActivityInfo;
+import com.android.launcher3.model.data.AppInfo;
 /**
  * Handles updates due to changes in package manager (app installed/updated/removed)
  * or when a user availability changes.
@@ -356,7 +359,42 @@ public class PackageUpdatedTask extends BaseModelUpdateTask {
             }
             bindUpdatedWidgets(dataModel);
         }
+         //cczheng add for load new install app on workspace 
+        if (LauncherAppState.isDisableAllApps()) {
+            android.util.Log.e("cczLauncher3", "updateToWorkSpace()");
+            updateToWorkSpace(context, app, appsList);
+        }//end
     }
+    //cczheng add for load new install app on workspace
+    public void updateToWorkSpace(Context context, LauncherAppState app , AllAppsList appsList){
+         ArrayList<Pair<ItemInfo, Object>> installQueue = new ArrayList<>();
+        // final List<UserHandle> profiles = UserManagerCompat.getInstance(context).getUserProfiles();
+        UserManager mUserManager = context.getSystemService(UserManager.class);
+        LauncherApps launcherApps = context.getSystemService(LauncherApps.class);
+        final List<UserHandle> profiles = mUserManager.getUserProfiles();
+        ArrayList<ItemInstallQueue.PendingInstallShortcutInfo> added 
+        = new ArrayList<ItemInstallQueue.PendingInstallShortcutInfo>();
+        
+        for (UserHandle user : profiles) {
+            // final List<LauncherActivityInfo> apps = LauncherAppsCompat.getInstance(context).getActivityList(null, user);
+            final List<LauncherActivityInfo> apps = launcherApps.getActivityList(null, user);
+            synchronized (this) {
+                for (LauncherActivityInfo info : apps) {
+                    for (AppInfo appInfo : appsList.data) {
+                        if(info.getComponentName().equals(appInfo.componentName)){
+                            ItemInstallQueue.PendingInstallShortcutInfo mPendingInstallShortcutInfo 
+                            =  new ItemInstallQueue.PendingInstallShortcutInfo(info.getComponentName().getPackageName(), info.getUser());
+                            added.add(mPendingInstallShortcutInfo);
+                            installQueue.add(mPendingInstallShortcutInfo.getItemInfo(context));
+                        }
+                    }
+                }
+            }
+        }
+        if (!added.isEmpty()) {
+            app.getModel().addAndBindAddedWorkspaceItems(installQueue);
+        }
+     }
 
     /**
      * Updates {@param si}'s intent to point to a new ComponentName.

```

## 3. Integrating the Patch

```bash
diff --git a/packages/apps/Launcher3/quickstep/src/com/android/launcher3/uioverrides/touchcontrollers/PortraitStatesTouchController.java b/packages/apps/Launcher3/quickstep/src/com/android/launcher3/uioverrides/touchcontrollers/PortraitStatesTouchController.java
index 59ade49761..3313c63b69 100644
--- a/packages/apps/Launcher3/quickstep/src/com/android/launcher3/uioverrides/touchcontrollers/PortraitStatesTouchController.java
+++ b/packages/apps/Launcher3/quickstep/src/com/android/launcher3/uioverrides/touchcontrollers/PortraitStatesTouchController.java
@@ -41,6 +41,7 @@ import com.android.quickstep.SystemUiProxy;
 import com.android.quickstep.util.LayoutUtils;
 import com.android.quickstep.views.RecentsView;
 import com.android.systemui.shared.system.InteractionJankMonitorWrapper;
+import com.android.launcher3.LauncherAppState;
 
 /**
  * Touch controller for handling various state transitions in portrait UI.
@@ -78,6 +79,11 @@ public class PortraitStatesTouchController extends AbstractStateChangeTouchContr
 
     @Override
     protected boolean canInterceptTouch(MotionEvent ev) {
+         //cczheng add 
+        if (LauncherAppState.isDisableAllApps()){
+            android.util.Log.e("Launcher3", "canInterceptTouch()");
+            return false;
+        }//end
         // If we are swiping to all apps instead of overview, allow it from anywhere.
         boolean interceptAnywhere = mLauncher.isInState(NORMAL);
         if (mCurrentAnimation != null) {
diff --git a/packages/apps/Launcher3/src/com/android/launcher3/LauncherAppState.java b/packages/apps/Launcher3/src/com/android/launcher3/LauncherAppState.java
index 10023b43d9..16744f9573 100644
--- a/packages/apps/Launcher3/src/com/android/launcher3/LauncherAppState.java
+++ b/packages/apps/Launcher3/src/com/android/launcher3/LauncherAppState.java
@@ -78,6 +78,10 @@ public class LauncherAppState implements SafeCloseable {
         return mContext;
     }
 
+    public static boolean isDisableAllApps() {
+        return true;
+    }
+
     public LauncherAppState(Context context) {
         this(context, LauncherFiles.APP_ICONS_DB);
         Log.v(Launcher.TAG, "LauncherAppState initiated");
diff --git a/packages/apps/Launcher3/src/com/android/launcher3/model/AddWorkspaceItemsTask.java b/packages/apps/Launcher3/src/com/android/launcher3/model/AddWorkspaceItemsTask.java
index a13fa55dff..02a6df614c 100644
--- a/packages/apps/Launcher3/src/com/android/launcher3/model/AddWorkspaceItemsTask.java
+++ b/packages/apps/Launcher3/src/com/android/launcher3/model/AddWorkspaceItemsTask.java
@@ -86,9 +86,14 @@ public class AddWorkspaceItemsTask extends BaseModelUpdateTask {
                     }
 
                     // b/139663018 Short-circuit this logic if the icon is a system app
-                    if (PackageManagerHelper.isSystemApp(app.getContext(), item.getIntent())) {
-                        continue;
-                    }
+                    // if (PackageManagerHelper.isSystemApp(app.getContext(), item.getIntent())) {
+                    //     continue;
+                    // }
+                    if (!LauncherAppState.isDisableAllApps()) {
+                        if (PackageManagerHelper.isSystemApp(app.getContext(), item.getIntent())) {
+                            continue;
+                        }
+                    }//end
                 }
 
                 if (item.itemType == LauncherSettings.Favorites.ITEM_TYPE_APPLICATION) {
diff --git a/packages/apps/Launcher3/src/com/android/launcher3/model/BaseModelUpdateTask.java b/packages/apps/Launcher3/src/com/android/launcher3/model/BaseModelUpdateTask.java
index a3a471775c..387f5d8151 100644
--- a/packages/apps/Launcher3/src/com/android/launcher3/model/BaseModelUpdateTask.java
+++ b/packages/apps/Launcher3/src/com/android/launcher3/model/BaseModelUpdateTask.java
@@ -67,7 +67,7 @@ public abstract class BaseModelUpdateTask implements ModelUpdateTask {
                 Log.d(TAG, "Ignoring model task since loader is pending=" + this);
             }
             // Loader has not yet run.
-            return;
+            //return;
         }
         execute(mApp, mDataModel, mAllAppsList);
     }
diff --git a/packages/apps/Launcher3/src/com/android/launcher3/model/ItemInstallQueue.java b/packages/apps/Launcher3/src/com/android/launcher3/model/ItemInstallQueue.java
index 217f523e14..a1313441e7 100644
--- a/packages/apps/Launcher3/src/com/android/launcher3/model/ItemInstallQueue.java
+++ b/packages/apps/Launcher3/src/com/android/launcher3/model/ItemInstallQueue.java
@@ -230,7 +230,7 @@ public class ItemInstallQueue {
         MODEL_EXECUTOR.post(this::flushQueueInBackground);
     }
 
-    private static class PendingInstallShortcutInfo extends ItemInfo {
+    public static class PendingInstallShortcutInfo extends ItemInfo {
 
         final Intent intent;
 
diff --git a/packages/apps/Launcher3/src/com/android/launcher3/model/LoaderTask.java b/packages/apps/Launcher3/src/com/android/launcher3/model/LoaderTask.java
index 2a0f9a6f67..b5c7f30a6e 100644
--- a/packages/apps/Launcher3/src/com/android/launcher3/model/LoaderTask.java
+++ b/packages/apps/Launcher3/src/com/android/launcher3/model/LoaderTask.java
@@ -105,6 +105,7 @@ import java.util.List;
 import java.util.Map;
 import java.util.Set;
 import java.util.concurrent.CancellationException;
+import android.util.Pair;
 
 /**
  * Runnable for the thread that loads the contents of the launcher:
@@ -220,6 +221,10 @@ public class LoaderTask implements Runnable {
                 logASplit(logger, "sanitizeData");
             }
 
+            if (LauncherAppState.isDisableAllApps()) {
+                android.util.Log.e("Launcher3", "verifyApplications()");
+                verifyApplications();
+            }
             verifyNotStopped();
             mResults.bindWorkspace(true /* incrementBindId */);
             logASplit(logger, "bindWorkspace");
@@ -327,6 +332,30 @@ public class LoaderTask implements Runnable {
         TraceHelper.INSTANCE.endSection(traceToken);
     }
 
+private void verifyApplications() {
+        final Context context = mApp.getContext();
+       ArrayList<Pair<ItemInfo, Object>> installQueue = new ArrayList<>();
+        final List<UserHandle> profiles = mUserManager.getUserProfiles();
+        for (UserHandle user : profiles) {
+            final List<LauncherActivityInfo> apps = mLauncherApps.getActivityList(null, user);
+         
+            ArrayList<ItemInstallQueue.PendingInstallShortcutInfo> added = new ArrayList<ItemInstallQueue.PendingInstallShortcutInfo>();
+            synchronized (this) {
+                for (LauncherActivityInfo app : apps) {
+                    ItemInstallQueue.PendingInstallShortcutInfo pendingInstallShortcutInfo
+                     = new ItemInstallQueue.PendingInstallShortcutInfo(app.getComponentName().getPackageName(), app.getUser());
+                    added.add(pendingInstallShortcutInfo);
+                    installQueue.add(pendingInstallShortcutInfo.getItemInfo(context));
+                    android.util.Log.d("Launcher3", "app pkg "+app.getComponentName().getPackageName());
+                }
+            }
+            if (!added.isEmpty()) {
+                android.util.Log.i("Launcher3", "installQueue.size "+installQueue.size());
+                mApp.getModel().addAndBindAddedWorkspaceItems(installQueue);
+            }
+        }
+    }
+
     public synchronized void stopLocked() {
         mStopped = true;
         this.notify();
diff --git a/packages/apps/Launcher3/src/com/android/launcher3/model/PackageUpdatedTask.java b/packages/apps/Launcher3/src/com/android/launcher3/model/PackageUpdatedTask.java
index 83fb3d1582..a4646b1dd0 100644
--- a/packages/apps/Launcher3/src/com/android/launcher3/model/PackageUpdatedTask.java
+++ b/packages/apps/Launcher3/src/com/android/launcher3/model/PackageUpdatedTask.java
@@ -58,6 +58,9 @@ import java.util.HashMap;
 import java.util.HashSet;
 import java.util.List;
 
+import android.util.Pair;
+import android.content.pm.LauncherActivityInfo;
+import com.android.launcher3.model.data.AppInfo;
 /**
  * Handles updates due to changes in package manager (app installed/updated/removed)
  * or when a user availability changes.
@@ -356,7 +359,42 @@ public class PackageUpdatedTask extends BaseModelUpdateTask {
             }
             bindUpdatedWidgets(dataModel);
         }
+         //cczheng add for load new install app on workspace 
+        if (LauncherAppState.isDisableAllApps()) {
+            android.util.Log.e("cczLauncher3", "updateToWorkSpace()");
+            updateToWorkSpace(context, app, appsList);
+        }//end
     }
+    //cczheng add for load new install app on workspace
+    public void updateToWorkSpace(Context context, LauncherAppState app , AllAppsList appsList){
+         ArrayList<Pair<ItemInfo, Object>> installQueue = new ArrayList<>();
+        // final List<UserHandle> profiles = UserManagerCompat.getInstance(context).getUserProfiles();
+        UserManager mUserManager = context.getSystemService(UserManager.class);
+        LauncherApps launcherApps = context.getSystemService(LauncherApps.class);
+        final List<UserHandle> profiles = mUserManager.getUserProfiles();
+        ArrayList<ItemInstallQueue.PendingInstallShortcutInfo> added 
+        = new ArrayList<ItemInstallQueue.PendingInstallShortcutInfo>();
+        
+        for (UserHandle user : profiles) {
+            // final List<LauncherActivityInfo> apps = LauncherAppsCompat.getInstance(context).getActivityList(null, user);
+            final List<LauncherActivityInfo> apps = launcherApps.getActivityList(null, user);
+            synchronized (this) {
+                for (LauncherActivityInfo info : apps) {
+                    for (AppInfo appInfo : appsList.data) {
+                        if(info.getComponentName().equals(appInfo.componentName)){
+                            ItemInstallQueue.PendingInstallShortcutInfo mPendingInstallShortcutInfo 
+                            =  new ItemInstallQueue.PendingInstallShortcutInfo(info.getComponentName().getPackageName(), info.getUser());
+                            added.add(mPendingInstallShortcutInfo);
+                            installQueue.add(mPendingInstallShortcutInfo.getItemInfo(context));
+                        }
+                    }
+                }
+            }
+        }
+        if (!added.isEmpty()) {
+            app.getModel().addAndBindAddedWorkspaceItems(installQueue);
+        }
+     }
 
     /**
      * Updates {@param si}'s intent to point to a new ComponentName.

```
