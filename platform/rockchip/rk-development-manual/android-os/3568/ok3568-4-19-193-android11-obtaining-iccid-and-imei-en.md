# OK3568 4.19.193 Android 11 Obtaining the SIM Card ICCID and IMEI

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 12/02/2026 | V1.0 | Initial release |

## 1. Requirement

Simply obtain the ICCID and IMEI in the app.

## 2. Solution

Obtaining device information such as IMEI and ICCID on Android 11 requires the `android.permission.READ_PRIVILEGED_PHONE_STATE` and `android.permission.READ_PHONE_STATE` permissions, and **`READ_PRIVILEGED_PHONE_STATE` is only granted to system-level apps (with a system ID)**.

In a project, if `targetSdkVersion` is less than 29, `null` is returned; if it is greater than 28, a `SecurityException` error occurs.

Therefore, grant the `READ_PRIVILEGED_PHONE_STATE` permission to a specific package name in the system.

### 2.1 Related Patch

```diff
diff --git a/frameworks/base/telephony/common/com/android/internal/telephony/TelephonyPermissions.java b/frameworks/base/telephony/common/com/android/internal/telephony/TelephonyPermissions.java
index 71a1964210..ab37d34772 100644
--- a/frameworks/base/telephony/common/com/android/internal/telephony/TelephonyPermissions.java
+++ b/frameworks/base/telephony/common/com/android/internal/telephony/TelephonyPermissions.java
@@ -320,6 +320,19 @@ public final class TelephonyPermissions {
             return true;
         }
+			//Herepackage nameascom.example.myapplicationgrant permissions to the APK
+     if (callingPackage != null && callingPackage.equals("com.example.myapplication")) {
+         Log.d(LOG_TAG, "com.example.myapplication permission check of "+message);
+         return true;
+     }
+
         return reportAccessDeniedToReadIdentifiers(context, subId, pid, uid, callingPackage,
                 message);
     }

```

### 2.2 Calling Method in the App

```java
// GetIMEI
TelephonyManager telephonyManager = getSystemService(TelephonyManager.class);
if (telephonyManager != null) {
    String imei = telephonyManager.getImei();
    // UseIMEIperform operations
    Log.d("OK3568", "start100:::::I have read imei: " + imei);
}

// GetICCID
// Method 1
TelephonyManager telephonyManager = getSystemService(TelephonyManager.class);
String iccid = telephonyManager.getSimSerialNumber();
Log.d("OK3568", "start300:::::I have read iccid: " + iccid);

// Method 2
String iccid = getICCID(this);
Log.d("OK3568", "start300:::::I have read iccid: " + iccid);

public String getICCID(Context context) {
String iccid;
TelephonyManager tm = (TelephonyManager) context.getSystemService(Context.TELEPHONY_SERVICE);
iccid = tm.getSimSerialNumber();
Log.d("OK3568", "start300:::::I have get iccid: ");
if (iccid == null || iccid.length() < 20) {
    SubscriptionManager sm = SubscriptionManager.from(context);
    if (ActivityCompat.checkSelfPermission(this, Manifest.permission.READ_PHONE_STATE) != PackageManager.PERMISSION_GRANTED) {
        // TODO: Consider calling
        //    ActivityCompat#requestPermissions
        // here to request the missing permissions, and then overriding
        //   public void onRequestPermissionsResult(int requestCode, String[] permissions,
        //                                          int[] grantResults)
        // to handle the case where the user grants the permission. See the documentation
        // for ActivityCompat#requestPermissions for more details.
        return "";
    }
    List<SubscriptionInfo> sis = sm.getActiveSubscriptionInfoList();
    if (sis.size() >= 1) {
        SubscriptionInfo si1 = sis.get(0); // SIM card 1
        iccid = si1.getIccId();
    }
}
return iccid;
}
```
