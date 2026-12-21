# OK3568 4.19.193 Android 11 Enabling a Third-Party APK to Receive the Boot Broadcast

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 14/08/2025 | V1.0 | Initial release |

## 1. Requirement

The customer's third-party APK wants to receive the boot broadcast or a custom boot broadcast sent by the system.

## 2. Source Code Modification

### 2.1 Enabling Third-Party APKs to Receive System Broadcasts

Starting from Android 10, apps other than system apps are not allowed to auto-start; this can be modified here.

It is recommended to filter by package name here so that other APKs are not affected.

Source path: `frameworks/base/services/core/java/com/android/server/wm/ActivityStarter.java`

```diff
diff --git a/services/core/java/com/android/server/wm/ActivityStarter.java b/services/core/java/com/android/server/wm/ActivityStarter.java
index 67cc026933fa..b7de6b88e377 100755
--- a/services/core/java/com/android/server/wm/ActivityStarter.java
+++ b/services/core/java/com/android/server/wm/ActivityStarter.java
@@ -1419,7 +1419,7 @@ class ActivityStarter {
                     realCallingUid, realCallingUidProcState, realCallingUidHasAnyVisibleWindow,
                     (originatingPendingIntent != null));
         }
-        return true;
+        return false;
     }
```

### 2.2 Having the System Actively Send a Custom Boot Broadcast After Boot

If you do not want to receive the boot broadcast, you can have the system send a custom broadcast that the APK can receive after receiving the broadcast.

Source path: `frameworks/base/services/core/java/com/android/server/policy/PhoneWindowManager.java`

```java
/** {@inheritDoc} */
@Override
public void systemReady() {
    // In normal flow, systemReady is called before other system services are ready.
    // So it is better not to bind keyguard here.
    mKeyguardDelegate.onSystemReady();

    mVrManagerInternal = LocalServices.getService(VrManagerInternal.class);
    if (mVrManagerInternal != null) {
        mVrManagerInternal.addPersistentVrModeStateListener(mPersistentVrModeListener);
    }

    readCameraLensCoverState();
    updateUiMode();
    mDefaultDisplayRotation.updateOrientationListener();
    synchronized (mLock) {
        mSystemReady = true;
        mHandler.post(new Runnable() {
            @Override
            public void run() {
                updateSettings();
            }
        });
        // If this happens, for whatever reason, systemReady came later than systemBooted.
        // And keyguard should be already bound from systemBooted
        if (mSystemBooted) {
            mKeyguardDelegate.onBootCompleted();
        }
    }
    //add code start
    IntentFilter intentFilter = new IntentFilter("android.intent.action.BOOT_COMPLETED");
    mContext.registerReceiver(mWallpaperChangedReceiver, intentFilter);
    //add code end
    mAutofillManagerInternal = LocalServices.getService(AutofillManagerInternal.class);


}

/** {@inheritDoc} */
@Override
public void systemBooted() {
    bindKeyguard();
    synchronized (mLock) {
        mSystemBooted = true;
        if (mSystemReady) {
            mKeyguardDelegate.onBootCompleted();
        }
    }
    startedWakingUp(ON_BECAUSE_OF_UNKNOWN);
    finishedWakingUp(ON_BECAUSE_OF_UNKNOWN);
    screenTurningOn(null);
    screenTurnedOn();
}

// add core start
BroadcastReceiver mWallpaperChangedReceiver  = new BroadcastReceiver() {
    @Override
    public void onReceive(Context context, Intent intent) {
        String action = intent.getAction();
        if (action.equals("android.intent.action.BOOT_COMPLETED")) {
            Slog.d("WindowManager", "android.intent.action.BOOT_COMPLETED");
            //Add the actions to be performed by the third-party APK here
            Intent selfIntent = new Intent(context, ReplaceIconActivity.class);
            selfIntent.addFlags(Intent.FLAG_ACTIVITY_NEW_TASK);
            mContext.startActivity(selfIntent);
        }
    }
};
//add core end
```

## 3. Android Studio Test Demo

Demo path: `src/main/java/com/example/myapplication/StartSelfReceiver.java`

```java
package com.example.myapplication;

import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import android.util.Log;


public class StartSelfReceiver extends BroadcastReceiver {
    @Override
    public void onReceive(Context context, Intent intent) {
        String action = intent.getAction();
        //When an Android device boots, it sends a boot broadcast:"android.intent.action.BOOT_COMPLETED"
        if (Intent.ACTION_BOOT_COMPLETED.equals(action)) {
            Log.d("TEST", "OK3568 receive boot broadcast+++++++++++++++++++++++++++");
        }
    }
}
```

Demo path: `src/main/AndroidManifest.xml`

```xml
<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
  package="com.example.myapplication">

  <uses-permission android:name="android.permission.RECEIVE_BOOT_COMPLETED" />

  <application
    android:allowBackup="true"
    android:icon="@mipmap/ic_launcher"
    android:label="@string/app_name"
    android:roundIcon="@mipmap/ic_launcher_round"
    android:supportsRtl="true"
    android:theme="@style/AppTheme">
    <receiver
      android:name=".StartSelfReceiver"
      android:enabled="true"
      android:exported="true"
      android:permission="android.permission.RECEIVE_BOOT_COMPLETED">
      <intent-filter android:priority="1000">
        <action android:name="android.intent.action.BOOT_COMPLETED"/>
        <category android:name="android.intent.category.DEFAULT"/>
      </intent-filter>
    </receiver>

    <activity android:name=".MainActivity">
      <intent-filter>
        <action android:name="android.intent.action.MAIN" />

        <category android:name="android.intent.category.LAUNCHER" />
        <category android:name="android.intent.category.HOME" />
        <category android:name="android.intent.category.DEFAULT" />
        <category android:name="android.intent.category.LAUNCHER_APP" />
      </intent-filter>
    </activity>
  </application>

</manifest>
```

## 4. Related Links

[Android 11.0 System Auto-starting Third-party Apps - CSDN blog](https://blog.csdn.net/baidu_41666295/article/details/131054154)
