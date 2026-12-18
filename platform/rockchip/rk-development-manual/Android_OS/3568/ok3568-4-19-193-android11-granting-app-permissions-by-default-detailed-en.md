# OK3568 4.19.193 Android 11 Granting App Permissions by Default in the System

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 27/02/2026 | V1.0 | Initial release |

## Overview

This guide describes how to modify the system's default permission grants for apps.

## 1. Adding the Patch

Source path: `frameworks/base/services/core/java/com/android/server/pm/permission/PermissionManagerService.java`

```diff
 diff --git a/frameworks/base/services/core/java/com/android/server/pm/permission/PermissionManagerService.java b/frameworks/base/services/core/java/com/android/server/pm/permission/PermissionManagerService.java
index 8d2363b6e8..e30c033210 100644
--- a/frameworks/base/services/core/java/com/android/server/pm/permission/PermissionManagerService.java
+++ b/frameworks/base/services/core/java/com/android/server/pm/permission/PermissionManagerService.java
@@ -2801,7 +2801,6 @@ public class PermissionManagerService extends IPermissionManager.Stub {
 //                    }
 //                    continue;
 //                }
-
                 if (bp.isRuntimeOnly() && !appSupportsRuntimePermissions) {
                     if (DEBUG_PERMISSIONS) {
                         Log.i(TAG, "Denying runtime-only permission " + bp.getName()
@@ -2823,19 +2822,23 @@ public class PermissionManagerService extends IPermissionManager.Stub {
                     // For all apps normal permissions are install time ones.
                     grant = GRANT_INSTALL;
                 } else if (bp.isRuntime()) {
-                    if (origPermissions.hasInstallPermission(bp.getName())
+                    if (pkg.getPackageName().contains("application package name")){
+                        grant = GRANT_INSTALL;
+                    }
+                    else if (origPermissions.hasInstallPermission(bp.getName())
                             || upgradedActivityRecognitionPermission != null) {
                         // Before Q we represented some runtime permissions as install permissions,
                         // in Q we cannot do this anymore. Hence upgrade them all.
-                        grant = GRANT_UPGRADE;
+                        grant = GRANT_INSTALL;
                     } else {
                         // For modern apps keep runtime permissions unchanged.
-                        grant = GRANT_RUNTIME;
+                        grant = GRANT_INSTALL;
                     }
                 } else if (bp.isSignature()) {
                     // For all apps signature permissions are install time ones.
                     allowedSig = grantSignaturePermission(perm, pkg, ps, bp, origPermissions);
-                    if (allowedSig) {
+
+                    if (true) {
                         grant = GRANT_INSTALL;
                     }
                 }

```

### 1.1 Command-Line Test

```shell
console:/ # dumpsys package "application package name"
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
