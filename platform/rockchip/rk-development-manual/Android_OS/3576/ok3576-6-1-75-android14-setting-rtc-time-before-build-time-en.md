# OK3576 6.1.75 Android 14 Setting the RTC Time Before the Build Time

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 31/07/2025 | V1.0 | Initial release |

## Overview

The Android system mechanism requires the system time to be later than the build time (to avoid issues such as expired applications or certificate verification). After a reboot, the system time automatically returns to the build time. This guide describes how to set the RTC time before the build time on OK3576 Android 14.

**Note:** this solution is based on OK3576-C Android 14 user materials R1.

## Source Code Modification

```diff
diff --git a/frameworks/base/services/core/java/com/android/server/SystemClockTime.java b/frameworks/base/services/core/java/com/android/server/SystemClockTime.java
index 46fbbb290e..6311c80cc2 100644
--- a/frameworks/base/services/core/java/com/android/server/SystemClockTime.java
+++ b/frameworks/base/services/core/java/com/android/server/SystemClockTime.java
@@ -90,18 +90,21 @@ public final class SystemClockTime {
      * device has a time that is better than a default like 1970-01-01.
      */
     public static void initializeIfRequired() {
-        // Use the most recent of Build.TIME, the root file system's timestamp, and the
-        // value of the ro.build.date.utc system property (which is in seconds).
-        final long systemBuildTime = Long.max(
-                1000L * SystemProperties.getLong("ro.build.date.utc", -1L),
-                Long.max(Environment.getRootDirectory().lastModified(), Build.TIME));
-        long currentTimeMillis = getCurrentTimeMillis();
-        if (currentTimeMillis < systemBuildTime) {
-            String logMsg = "Current time only " + currentTimeMillis
-                    + ", advancing to build time " + systemBuildTime;
-            Slog.i(TAG, logMsg);
-            setTimeAndConfidence(systemBuildTime, TIME_CONFIDENCE_LOW, logMsg);
-        }
+//        // Use the most recent of Build.TIME, the root file system's timestamp, and the
+//        // value of the ro.build.date.utc system property (which is in seconds).
+//     // long currentTimeMillis = getCurrentTimeMillis();
+//     // if (currentTimeMillis < 0L) {
+//        final long systemBuildTime = Long.max(
+//                1000L * SystemProperties.getLong("ro.build.date.utc", -1L),
+//                Long.max(Environment.getRootDirectory().lastModified(), Build.TIME));
+//        long currentTimeMillis = getCurrentTimeMillis();
+//        if (currentTimeMillis < systemBuildTime) {
+//            String logMsg = "Current time only " + currentTimeMillis
+//                    + ", advancing to build time " + systemBuildTime;
+//            Slog.i(TAG, logMsg);
+//            setTimeAndConfidence(systemBuildTime, TIME_CONFIDENCE_LOW, logMsg);
+//        }
+//     //}
     }

     /**
```

## Test Method

After building according to the user build manual, flash the `update.img` image. Do not connect the development board to the network (it would automatically update the time). If you later want the RTC time auto-update to be disabled by default after flashing an image, refer to the patch below. Set the RTC time before the build time and reboot to check whether the setting was successful.

```diff
diff --git a/frameworks/base/packages/SettingsProvider/res/values/defaults.xml b/frameworks/base/packages/SettingsProvider/res/values/defaults.xml
index b45e50e2d0..e4a3028735 100644
--- a/frameworks/base/packages/SettingsProvider/res/values/defaults.xml
+++ b/frameworks/base/packages/SettingsProvider/res/values/defaults.xml
@@ -30,7 +30,7 @@
     <string name="def_satellite_mode_radios" translatable="false"></string>
     <integer name="def_satellite_mode_enabled" translatable="false">0</integer>
     <string name="def_bluetooth_disabled_profiles" translatable="false">0</string>
-    <bool name="def_auto_time">true</bool>
+    <bool name="def_auto_time">false</bool>
     <bool name="def_auto_time_zone">true</bool>
     <bool name="def_accelerometer_rotation">false</bool>
     <!-- Default screen brightness, from 0 to 255.  102 is 40%. -->
```
