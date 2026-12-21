# OK3568 4.19.193 Android 11 Hiding the Navigation Bar and Status Bar by Default

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/12/2025 | V1.0 | Initial release |

## 1. Modifying the Source Code

### 1.1 Hiding the Navigation Bar

Source path: `frameworks/base/core/res/res/values/dimens.xml`

```diff
diff --git a/frameworks/base/core/res/res/values/dimens.xml b/frameworks/base/core/res/res/values/dimens.xml
index d165930d3c..3c585a502e 100644
--- a/frameworks/base/core/res/res/values/dimens.xml
+++ b/frameworks/base/core/res/res/values/dimens.xml
@@ -46,9 +46,9 @@
     <!-- Total height of QQS with two rows to fit media player (quick_qs_offset_height + 176) -->
     <dimen name="quick_qs_total_height_with_media">224dp</dimen>
     <!-- Height of the bottom navigation / system bar. -->
-    <dimen name="navigation_bar_height">48dp</dimen>
+    <dimen name="navigation_bar_height">0dp</dimen>
     <!-- Height of the bottom navigation bar in portrait; often the same as @dimen/navigation_bar_height -->
-    <dimen name="navigation_bar_height_landscape">48dp</dimen>
+    <dimen name="navigation_bar_height_landscape">0dp</dimen>
     <!-- Width of the navigation bar when it is placed vertically on the screen -->
     <dimen name="navigation_bar_width">48dp</dimen>
     <!-- How much we expand the touchable region of the status bar below the notch to catch touches

```

### 1.2 Hiding the Status Bar

Source path: `frameworks/base/packages/SystemUI/res/layout/status_bar.xml`

```diff
@@ -26,6 +26,7 @@
     android:id="@+id/status_bar"
 
     android:orientation="vertical"
 
     android:focusable="false"
 
+    android:visibility="gone"
 
     android:descendantFocusability="afterDescendants"
 
     android:accessibilityPaneTitle="@string/status_bar"
 
     >
```

### 1.3 Disabling the Status Bar Pull-Down

```diff
diff --git a/base/packages/SystemUI/src/com/android/systemui/keyguard/KeyguardViewMediator.java b/base/packages/SystemUI/src/com/android/systemui/keyguard/KeyguardViewMediator.java
index 75f4809d7..ea6f5e484 100644
--- a/base/packages/SystemUI/src/com/android/systemui/keyguard/KeyguardViewMediator.java
+++ b/base/packages/SystemUI/src/com/android/systemui/keyguard/KeyguardViewMediator.java
@@ -2042,12 +2042,14 @@ public class KeyguardViewMediator extends SystemUI implements Dumpable {
                 flags |= StatusBarManager.DISABLE_RECENT;
             }

+            flags = StatusBarManager.DISABLE_EXPAND;
             if (DEBUG) {
                 Log.d(TAG, "adjustStatusBarLocked: mShowing=" + mShowing + " mOccluded=" + mOccluded
                         + " isSecure=" + isSecure() + " force=" + forceHideHomeRecentsButtons
                         +  " --> flags=0x" + Integer.toHexString(flags));
             }

             mStatusBarManager.disable(flags);
         }
     }
```

## 2. Building

Build SystemUI individually or perform a full build, then flash to verify.
