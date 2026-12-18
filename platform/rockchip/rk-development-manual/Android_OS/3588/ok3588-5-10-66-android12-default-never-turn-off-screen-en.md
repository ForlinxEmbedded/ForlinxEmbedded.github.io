# OK3588 5.10.66 Android 12 Keeping the Screen on by Default

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2025 | V1.0 | Initial release |

## Overview

This guide provides a method to configure the system to never turn off the screen by default.

## 1. Requirement

During testing, the customer found that after setting the screen timeout to Never in the system, the screen turned off after about 24 days. They want the screen to never turn off by default.

## 2. Solution

Cause: The `def_screen_off_timeout` variable in `defaults.xml` is of type `int`, and its maximum value is `0x7fffffff`, which translates to about 24 days. Therefore, assign the maximum value of type `long` in `PowerManagerService.java`.

```diff
diff --git a/device/rockchip/rk3588/overlay/frameworks/base/packages/SettingsProvider/res/values/defaults.xml b/device/rockchip/rk3588/overlay/frameworks/base/packages/SettingsProvider/res/values/defaults.xml
index 5929665251..471e814886 100755
--- a/device/rockchip/rk3588/overlay/frameworks/base/packages/SettingsProvider/res/values/defaults.xml
+++ b/device/rockchip/rk3588/overlay/frameworks/base/packages/SettingsProvider/res/values/defaults.xml
@@ -17,7 +17,7 @@
  */
 -->
 <resources>
-    <integer name="def_screen_off_timeout">0x7fffffff</integer>
+    <integer name="def_screen_off_timeout">-1</integer>
    <!-- Initial value for the Settings.Secure.IMMERSIVE_MODE_CONFIRMATIONS setting,
          which is a comma separated list of packages that no longer need confirmation
          for immersive mode.

diff --git a/frameworks/base/services/core/java/com/android/server/power/PowerManagerService.java b/frameworks/base/services/core/java/com/android/server/power/PowerManagerService.java
index 8c7d257d27..24da6214c6 100644
--- a/frameworks/base/services/core/java/com/android/server/power/PowerManagerService.java
+++ b/frameworks/base/services/core/java/com/android/server/power/PowerManagerService.java

@@ -2808,6 +2815,15 @@ public final class PowerManagerService extends SystemService
         if (attentiveTimeout >= 0) {
             timeout = Math.min(timeout, attentiveTimeout);
         }

+        long forlinx_timeout = mScreenOffTimeoutSetting;
+        if(forlinx_timeout < 0)
+        {
+            forlinx_timeout = mMaximumScreenOffTimeoutFromDeviceAdmin;
+            return forlinx_timeout;
+        }
+
         return Math.max(timeout, mMinimumScreenOffTimeoutConfig);
     }
```
