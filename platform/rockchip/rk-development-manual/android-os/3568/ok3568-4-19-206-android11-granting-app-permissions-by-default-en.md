# OK3568 4.19.206 Android 11 Granting App Permissions by Default in the System

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## 1. Adding the Patch

Source path: `frameworks/base/services/core/java/com/android/server/pm/permission/DefaultPermissionGrantPolicy.java`

```diff
diff --git a/base/services/core/java/com/android/server/pm/permission/DefaultPermissionGrantPolicy.java b/base/services/core/java/com/android/server/pm/permission/DefaultPermissionGrantPolicy.java
index cd53fb9ba..d9bc55a5b 100644
--- a/base/services/core/java/com/android/server/pm/permission/DefaultPermissionGrantPolicy.java
+++ b/base/services/core/java/com/android/server/pm/permission/DefaultPermissionGrantPolicy.java
@@ -97,7 +97,7 @@ import java.util.Set;
  */
 public final class DefaultPermissionGrantPolicy {
     private static final String TAG = "DefaultPermGrantPolicy"; // must be <= 23 chars
-    private static final boolean DEBUG = false;
+    private static final boolean DEBUG = true;
 
     @PackageManager.ResolveInfoFlags
     private static final int DEFAULT_INTENT_QUERY_FLAGS =
@@ -203,6 +203,18 @@ public final class DefaultPermissionGrantPolicy {
         STORAGE_PERMISSIONS.add(Manifest.permission.ACCESS_MEDIA_LOCATION);
     }
// Add the permissions to be granted here
+    private static final Set<String> ENIGMA_PERMISSIONS = new ArraySet<>();
+    static {
+        ENIGMA_PERMISSIONS.add(Manifest.permission.CAMERA);
+        ENIGMA_PERMISSIONS.add(Manifest.permission.RECORD_AUDIO);
+        ENIGMA_PERMISSIONS.add(Manifest.permission.REBOOT);
+        ENIGMA_PERMISSIONS.add(Manifest.permission.ACCESS_NETWORK_STATE);
+        ENIGMA_PERMISSIONS.add(Manifest.permission.READ_PHONE_STATE);
+        ENIGMA_PERMISSIONS.add(Manifest.permission.ACCESS_WIFI_STATE);
+        ENIGMA_PERMISSIONS.add(Manifest.permission.ACCESS_FINE_LOCATION);
+    }
+
     private static final int MSG_READ_DEFAULT_PERMISSION_EXCEPTIONS = 1;
 
     private static final String ACTION_TRACK = "com.android.fitness.TRACK";
@@ -527,6 +539,20 @@ public final class DefaultPermissionGrantPolicy {
         String[] calendarSyncAdapterPackages = (syncAdapterPackagesProvider != null) ?
                 syncAdapterPackagesProvider.getPackages(CalendarContract.AUTHORITY, userId) : null;
 
+        //forlinx
+        final String enigmaPackageName = "app package name";
+        PackageInfo enigma_pkg = pm.getPackageInfo(enigmaPackageName);
+        // PackageParser.Package enigmaPackage = getSystemPackage(enigmaPackageName);
+        Log.i(TAG, "Forlinx::::::::::::Granting permissions to enigma start1:");
+        if (enigma_pkg != null
+                && doesPackageSupportRuntimePermissions(enigma_pkg)) {
+                    Log.i(TAG, "Forlinx::::::::::::Granting permissions to enigma start2:");
+            // grantRuntimePermissions(pm, enigma_pkg, ENIGMA_PERMISSIONS, true, userId);
+            grantPermissionsToPackage(pm, enigmaPackageName, userId, false /* ignoreSystemPackage */,
+            true /*whitelistRestrictedPermissions*/, ENIGMA_PERMISSIONS);
+        }
+
+
         // Installer
         grantSystemFixedPermissionsToSystemPackage(pm,
                 ArrayUtils.firstOrNull(getKnownPackages(
```

### 1.1 Command-Line Test

```plain
console:/ # dumpsys package "app package name"
...
    requested permissions:
      android.permission.INTERNET
      android.permission.INSTALL_PACKAGES
      android.permission.REQUEST_INSTALL_PACKAGES
      android.permission.CAMERA
      android.permission.VIBRATE
      android.permission.CHANGE_NETWORK_STATE
      android.permission.ACCESS_NETWORK_STATE
      android.permission.ACCESS_WIFI_STATE
      android.permission.CHANGE_WIFI_STATE
      android.permission.ACCESS_FINE_LOCATION
      android.permission.WRITE_SETTINGS
      android.permission.READ_OWNER_DATA
      android.permission.WRITE_OWNER_DATA
      android.permission.RECORD_AUDIO
      android.permission.READ_PHONE_STATE
      android.permission.MODIFY_AUDIO_SETTINGS
      android.permission.BLUETOOTH
      android.permission.BLUETOOTH_ADMIN
      android.permission.BLUETOOTH_CONNECT
      android.permission.ACCESS_COARSE_LOCATION
      android.permission.BLUETOOTH_SCAN
      android.permission.BLUETOOTH_ADVERTISE
      android.permission.SCHEDULE_EXACT_ALARM
      android.permission.WAKE_LOCK
      com.enigma.robot.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION
    install permissions:
      android.permission.WRITE_SETTINGS: granted=true
      android.permission.ACCESS_FINE_LOCATION: granted=true, flags=[ USER_SENSITIVE_WHEN_GRANTED|USER_SENSITIVE_WHEN_DENIED]
      android.permission.MODIFY_AUDIO_SETTINGS: granted=true
      android.permission.CHANGE_NETWORK_STATE: granted=true
      com.enigma.robot.DYNAMIC_RECEIVER_NOT_EXPORTED_PERMISSION: granted=true
      android.permission.BLUETOOTH: granted=true
      android.permission.INTERNET: granted=true
      android.permission.BLUETOOTH_ADMIN: granted=true
      android.permission.ACCESS_COARSE_LOCATION: granted=true, flags=[ USER_SENSITIVE_WHEN_GRANTED|USER_SENSITIVE_WHEN_DENIED]
      android.permission.READ_PHONE_STATE: granted=true, flags=[ USER_SENSITIVE_WHEN_GRANTED|USER_SENSITIVE_WHEN_DENIED]
      android.permission.CHANGE_WIFI_STATE: granted=true
      android.permission.ACCESS_NETWORK_STATE: granted=true
      android.permission.CAMERA: granted=true, flags=[ USER_SENSITIVE_WHEN_GRANTED|USER_SENSITIVE_WHEN_DENIED]
      android.permission.VIBRATE: granted=true
      android.permission.ACCESS_WIFI_STATE: granted=true
      android.permission.RECORD_AUDIO: granted=true, flags=[ USER_SENSITIVE_WHEN_GRANTED|USER_SENSITIVE_WHEN_DENIED]
      android.permission.WAKE_LOCK: granted=true
...
```

**Requested permissions are the permissions the app wants to request from the system; installed permissions are those already granted.**

Generally, there are two reasons a permission cannot be requested: (1) the permission does not exist in the current Android version. For example, `BLUETOOTH_SCAN`, `BLUETOOTH_CONNECT`, and `BLUETOOTH_ADVERTISE` above are Android 12 permissions, so they cannot be requested here (they cannot be found in `frameworks/base/core/res/AndroidManifest.xml`). For Android 11, it is sufficient to obtain `BLUETOOTH` and `BLUETOOTH_ADMIN`.

2. The app permission level is too low: some permissions may not be granted to non-system or non-platform apps.

### 1.2 Problems Encountered

After granting the `REQUEST_INSTALL_PACKAGES` permission to the customer's app, the system gets stuck at init. **This can only be reproduced after a full build; it does not reproduce when the app is installed separately and rebooted.** The error means that the customer's app cannot request the `REQUEST_INSTALL_PACKAGES` permission.
