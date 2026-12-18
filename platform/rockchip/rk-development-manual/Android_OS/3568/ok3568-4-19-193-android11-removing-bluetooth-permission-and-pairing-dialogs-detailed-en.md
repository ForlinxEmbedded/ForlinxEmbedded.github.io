# OK3568 4.19.193 Android 11 Removing the Bluetooth Permission and Pairing Dialogs

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 09/12/2024 | V1.0 | Initial release |

## Overview

This guide describes how to remove the Bluetooth permission and pairing prompt dialogs.

## 1. Bluetooth Permission Dialog

### 1.1 Symptom

When a customer requests a Bluetooth scan in an app, the following dialog appears. We want to remove it.
![Bluetooth permission dialog](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-removing-bluetooth-permission-and-pairing-dialogs-detailed-en/1733730506676_7a05c5ac_c58d_49a9_999d_544212037fe7.png)

### 1.2 Solution

```diff
diff --git a/apps/Settings/res/values/config.xml b/apps/Settings/res/values/config.xml
index de0dcfbcb..b1501406e 100755
--- a/apps/Settings/res/values/config.xml
+++ b/apps/Settings/res/values/config.xml
@@ -261,7 +261,7 @@

     <!-- Whether the bluetooth activation confirmation dialogs should be auto dismissed.
          Can be overridden for specific product builds. -->
-    <bool name="auto_confirm_bluetooth_activation_dialog">false</bool>
+    <bool name="auto_confirm_bluetooth_activation_dialog">true</bool>

     <!-- Whether the device name is shown in About device or not -->
     <bool name="config_show_device_name">true</bool>
```

```diff
diff --git a/apps/Settings/src/com/android/settings/bluetooth/RequestPermissionActivity.java b/apps/Settings/src/com/android/settings/blue                                                tooth/RequestPermissionActivity.java
index 4446fb6d8..750003c3f 100644
--- a/apps/Settings/src/com/android/settings/bluetooth/RequestPermissionActivity.java
+++ b/apps/Settings/src/com/android/settings/bluetooth/RequestPermissionActivity.java
@@ -64,7 +64,7 @@ public class RequestPermissionActivity extends Activity implements

     private int mRequest;

-    private AlertDialog mDialog;
+    // private AlertDialog mDialog;

     private BroadcastReceiver mReceiver;

@@ -175,6 +182,7 @@ public class RequestPermissionActivity extends Activity implements
             }
             builder.setCancelable(false);
         } else {
diff --git a/apps/Settings/src/com/android/settings/bluetooth/RequestPermissionActivity.java b/apps/Settings/src/com/android/settings/blue
tooth/RequestPermissionActivity.java
index 4446fb6d8..750003c3f 100644
--- a/apps/Settings/src/com/android/settings/bluetooth/RequestPermissionActivity.java
+++ b/apps/Settings/src/com/android/settings/bluetooth/RequestPermissionActivity.java
@@ -64,7 +64,7 @@ public class RequestPermissionActivity extends Activity implements

     private int mRequest;

-    private AlertDialog mDialog;
+    // private AlertDialog mDialog;

     private BroadcastReceiver mReceiver;

@@ -191,10 +199,12 @@ public class RequestPermissionActivity extends Activity implements
             builder.setPositiveButton(getString(R.string.allow), this);
             builder.setNegativeButton(getString(R.string.deny), this);
         }
-
         builder.setOnDismissListener(this);
-        mDialog = builder.create();
-        mDialog.show();
+        // mDialog = builder.create();
+        // mDialog.show();
+        proceedAndFinish();
     }

     @Override
@@ -277,9 +287,9 @@ public class RequestPermissionActivity extends Activity implements
             returnCode = RESULT_CANCELED;
         }

-        if (mDialog != null) {
-            mDialog.dismiss();
-        }
+        // if (mDialog != null) {
+        //     mDialog.dismiss();
+        // }

         setResult(returnCode);
         finish();
(END)
```

## 2. Bluetooth Pairing Dialog: Silently Confirming Pairing

### 2.1 Symptom
![Bluetooth pairing dialog](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-removing-bluetooth-permission-and-pairing-dialogs-detailed-en/1733730506656_c4809c57_22c9_414b_be1d_e2d79e6196e3.png)

### 2.2 Solution

```diff
diff --git a/apps/Settings/src/com/android/settings/bluetooth/BluetoothPairingDialog.java b/apps/Settings/src/com/android/settings/bluetooth/BluetoothPairingDialog.java
index 0cd36d0f4..28ed6203e 100644
--- a/apps/Settings/src/com/android/settings/bluetooth/BluetoothPairingDialog.java
+++ b/apps/Settings/src/com/android/settings/bluetooth/BluetoothPairingDialog.java
@@ -23,6 +23,7 @@ import android.content.Context;
 import android.content.Intent;
 import android.content.IntentFilter;
 import android.os.Bundle;
+import android.util.Log;

 import androidx.annotation.VisibleForTesting;
 import androidx.fragment.app.FragmentActivity;
@@ -70,10 +77,26 @@ public class BluetoothPairingDialog extends FragmentActivity {
         getWindow().addSystemFlags(SYSTEM_FLAG_HIDE_NON_SYSTEM_OVERLAY_WINDOWS);
         Intent intent = getIntent();
         if (intent.getParcelableExtra(BluetoothDevice.EXTRA_DEVICE) == null) {
             // Error handler for the case that dialog is started from adb command.
             finish();
             return;
         }
+
+        BluetoothDevice device = intent.getParcelableExtra(BluetoothDevice.EXTRA_DEVICE);
+        try {
+            device.setPairingConfirmation(true);
+            finish();
+            return;
+        } catch (Exception e) {
+            Log.e("Forlinx", "Failed to pair::::::::::::::::::", e);
+        }
```
