# OK3568 4.19.193 Android 11 Date Resets After Setting RTC Time and Rebooting

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 05/01/2026 | V1.0 | Initial release |

## Overview

This guide provides a solution to the problem that the date resets after setting the RTC time and rebooting the system.

Symptom: if the current time is set to a date before 2020, the system reverts to network time after a reboot.

Solution: in Android, when setting the time, if the time is later than the compile time, the current time is returned, so simply remove this logic.

Source file location: `frameworks/base/services/core/java/com/android/server/AlarmManagerService.java`

```diff
@@ -1507,14 +1507,14 @@ class AlarmManagerService extends SystemService {
             // Ensure that we're booting with a halfway sensible current time.  Use the
             // most recent of Build.TIME, the root file system's timestamp, and the
             // value of the ro.build.date.utc system property (which is in seconds).
-            final long systemBuildTime =  Long.max(
-                    1000L * SystemProperties.getLong("ro.build.date.utc", -1L),
-                    Long.max(Environment.getRootDirectory().lastModified(), Build.TIME));
-            if (mInjector.getCurrentTimeMillis() < systemBuildTime) {
-                Slog.i(TAG, "Current time only " + mInjector.getCurrentTimeMillis()
-                        + ", advancing to build time " + systemBuildTime);
-                mInjector.setKernelTime(systemBuildTime);
-            }
+            // final long systemBuildTime =  Long.max(
+            //         1000L * SystemProperties.getLong("ro.build.date.utc", -1L),
+            //         Long.max(Environment.getRootDirectory().lastModified(), Build.TIME));
+            // if (mInjector.getCurrentTimeMillis() < systemBuildTime) {
+            //     Slog.i(TAG, "Current time only " + mInjector.getCurrentTimeMillis()
+            //             + ", advancing to build time " + systemBuildTime);
+            //     F(systemBuildTime);
+            // }
```
