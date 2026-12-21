# OK3568 4.19.193 Android 11 Importing a Self-Compiled framework.jar into Android Studio

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 21/07/2025 | V1.0 | Initial release |

## Overview

This guide describes how to import a self-compiled `framework.jar` into Android Studio (AS).

## 1. Locating the Compiled JAR File

```json
Android 9/10:
out/soong/.intermediates/frameworks/base/framework/android_common/combined/framework.jar

Android 11:
out/soong/.intermediates/frameworks/base/framework-minus-apex/android_common/combined/framework-minus-apex.jar
```

## 2. Adding It to Android Studio

Add `framework-minus-apex.jar` to the `project -> app -> libs` directory.

## 3. Modifying build.gradle in Android Studio

Modify the module's `build.gradle` file.

```diff
allprojects {
    repositories {
        google()
        jcenter()
    }
+    gradle.projectsEvaluated {
+        tasks.withType(JavaCompile) {
+            options.compilerArgs.add('-Xbootclasspath/p:app/libs/framework-minus-apex.jar') +       }
+    }
}
```

- `-Xbootclasspath`: overrides the contents of `-bootclasspath`
- `-Xbootclasspath/a`: appends after the contents of `-bootclasspath`
- `-Xbootclasspath/p`: inserts before the contents of `-bootclasspath`

Modify the `build.gradle` file inside the app.

```json
dependencies {
+    compileOnly files('libs/framework-minus-apex.jar')
    implementation 'androidx.appcompat:appcompat:1.1.0'
    implementation 'com.google.android.material:material:1.1.0'
    implementation 'androidx.constraintlayout:constraintlayout:1.1.3'
    testImplementation 'junit:junit:4.+'
    androidTestImplementation 'androidx.test.ext:junit:1.1.1'
    androidTestImplementation 'androidx.test.espresso:espresso-core:3.2.0'
}
```

## 4. Generating a Signed APK

Let us try using the `setTime` method of `AlarmManager`.

```java
//MainActivity.java
package com.example.myapplication;

import androidx.appcompat.app.AppCompatActivity;

import android.os.Bundle;
import android.os.SystemProperties;
import android.os.UserHandle;
import android.view.View;
import android.widget.Button;

import com.android.server.am.UserControllerProto;

import java.util.Calendar;

public class MainActivity extends AppCompatActivity {
    private Button btn;
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);

        btn = findViewById(R.id.api_1);

        btn.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                Calendar calendar = Calendar.getInstance();
                calendar.set(2011, 11, 12, 12, 12, 11);
                NewAlarmHelper.setRtcTime(MainActivity.this,calendar.getTimeInMillis());
            }
        });
    }
}
```

```java
//NewAlarmHelper.java
package com.example.myapplication;

import android.app.AlarmManager;

import android.app.PendingIntent;
import android.content.Context;
import android.content.Intent;
import android.util.Log;
public class NewAlarmHelper {
    public static void setRtcTime(Context mContext,long time){
        Log.d("Forlinx", "NewAlarmHelper::::::setRtcTime()");
        AlarmManager mAlarmManager = (AlarmManager) mContext.getSystemService(Context.ALARM_SERVICE);
        mAlarmManager.setTime(time);
        Log.d("Forlinx", "NewAlarmHelper::::::start2");
    }
}
```

![Generating a signed APK in Android Studio](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-importing-self-compiled-framework-jar-into-as-en/20201117141139460.gif)

The APK is generated at `project/app/release/app-release.apk`.

## 5. Installing the APK

You can press the button to test and check that the system time has been changed.

```shell
adb install app-release.apk
```

## 6. Common Issues

The following error occurs when running `adb install`:

```verilog
PS E:\LanTianProject\app\debug> adb install .\app-release.apk
Performing Streamed Install
adb: failed to install .\app-release.apk: Failure [INSTALL_FAILED_UPDATE_INCOMPATIBLE: Package com.example.myapplication signatures do not match pre
viously installed version; ignoring!]
```

The cause is that an APK with the same name (a debug version) is already installed on the target device, and the debug version is not signed.

Solution: uninstall the APK with the same name, then install again.

```shell
adb uninstall package name
```
