# OK3568 4.19.206 Android 11 Removing the Bluetooth Scan Permission Dialog

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## 1. Symptom

When a user requests a Bluetooth scan in an app, the following dialog appears. We want to remove it.
![Bluetooth permission dialog](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/android-os/3568/ok3568-4-19-206-android11-removing-bluetooth-scan-permission-dialog-en/d48_03_img001.png)

## 2. Solution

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
