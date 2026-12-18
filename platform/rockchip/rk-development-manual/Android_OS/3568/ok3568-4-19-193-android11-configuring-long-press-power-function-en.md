# OK3568 4.19.193 Android 11 Configuring the Long-Press Power Button Function

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 06/02/2025 | V1.0 | Initial release |

## 1. Introduction

By configuring `config.xml`, modify the function implemented by long-pressing the development board's power button.

## 2. Modification Method

`source/frameworks/base/core/res/res/values/config.xml`

At approximately line 921, modify the number in the red box in the figure below.
![config.xml setting](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-configuring-long-press-power-function-en/1738812242536_889a310d_1ab6_42b5_ade3_07b55c9fc28e.png)

Each option corresponds to the following effect. For example, the current configuration implements powering off the development board when the power button is pressed.

- `0` - Nothing: do nothing when the power button is long-pressed.
- `1` - Global actions menu: long-pressing the power button displays the global actions menu (for example, power off, restart, etc.).
- `2` - Power off (with confirmation): long-pressing the power button displays a power-off confirmation dialog, and the user needs to confirm whether to power off.
- `3` - Power off (without confirmation): long-pressing the power button powers off directly without confirmation.
- `4` - Go to voice assist: long-pressing the power button starts the voice assistant.
- `5` - Go to assistant (`Settings.Secure.ASSISTANT`): long-pressing the power button starts the assistant app specified in Settings.

## 3. New Function Test

`frameworks/base/core/res/res/values/config.xml`

A restart option is added here, with matching key value `6`.

```plain
diff --git a/frameworks/base/core/res/res/values/config.xml b/frameworks/base/core/res/res/values/config.xml
index c1e3026ee4..73ed957739 100644
--- a/frameworks/base/core/res/res/values/config.xml
+++ b/frameworks/base/core/res/res/values/config.xml
@@ -917,8 +917,9 @@
             3 - Power off (without confirmation)
             4 - Go to voice assist
             5 - Go to assistant (Settings.Secure.ASSISTANT)
+            6 - Reboot
     -->
-    <integer name="config_longPressOnPowerBehavior">1</integer>
+    <integer name="config_longPressOnPowerBehavior">6</integer>

     <!-- Control the behavior when the user long presses the power button for a long time.
             0 - Nothing
```

`frameworks/base/services/core/java/com/android/server/policy/PhoneWindowManager.java`

```plain
diff --git a/frameworks/base/services/core/java/com/android/server/policy/PhoneWindowManager.java b/frameworks/base/services/core/java/com/android/server/policy/PhoneWindowManager.java
index d966f36bec..276d83e951 100755
--- a/frameworks/base/services/core/java/com/android/server/policy/PhoneWindowManager.java
+++ b/frameworks/base/services/core/java/com/android/server/policy/PhoneWindowManager.java
@@ -268,6 +268,7 @@ public class PhoneWindowManager implements WindowManagerPolicy {
     static final int LONG_PRESS_POWER_SHUT_OFF_NO_CONFIRM = 3;
     static final int LONG_PRESS_POWER_GO_TO_VOICE_ASSIST = 4;
     static final int LONG_PRESS_POWER_ASSISTANT = 5; // Settings.Secure.ASSISTANT
+    static final int LONG_PRESS_POWER_REBOOT =6; //reboot		//6

     // must match: config_veryLongPresOnPowerBehavior in config.xml
     static final int VERY_LONG_PRESS_POWER_NOTHING = 0;
@@ -1337,6 +1338,12 @@ public class PhoneWindowManager implements WindowManagerPolicy {
                 final int powerKeyDeviceId = Integer.MIN_VALUE;
                 launchAssistAction(null, powerKeyDeviceId);
                 break;
+            case LONG_PRESS_POWER_REBOOT:		//
+                mPowerKeyHandled = true;
+                performHapticFeedback(HapticFeedbackConstants.LONG_PRESS, false,
+                        "Power - Long Press - reboot");
+                reboot();
+                break;
         }
     }

@@ -5719,6 +5726,8 @@ public class PhoneWindowManager implements WindowManagerPolicy {
                 return "LONG_PRESS_POWER_GO_TO_VOICE_ASSIST";
             case LONG_PRESS_POWER_ASSISTANT:
                 return "LONG_PRESS_POWER_ASSISTANT";
+            case LONG_PRESS_POWER_REBOOT:
+                return "LONG_PRESS_POWER_REBOOT";			//Return diagnostic text for debugging
             default:
                 return Integer.toString(behavior);
         }
```
