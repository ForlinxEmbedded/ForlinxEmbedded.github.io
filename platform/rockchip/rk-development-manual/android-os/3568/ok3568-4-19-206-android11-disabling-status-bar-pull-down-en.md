# OK3568 4.19.206 Android 11 Disabling the Status Bar Pull-Down at Boot

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

On the unlocked screen, the status bar pull-down is mainly configured by setting flags in `adjustStatusBarLocked()`.

Source path: `framework/base/packages/SystemUI/src/com/android/systemui/keyguard/KeyguardViewMediator.java`

```java
private void adjustStatusBarLocked(boolean forceHideHomeRecentsButtons,
                                   boolean forceClearFlags) {
    if (mStatusBarManager == null) {
        mStatusBarManager = (StatusBarManager)
                             mContext.getSystemService(Context.STATUS_BAR_SERVICE);
    }

    if (mStatusBarManager == null) {
        Log.w(TAG, "Could not get status bar manager");
    } else {
        // Disable aspects of the system/status/navigation bars that must not be re-enabled by
        // windows that appear on top, ever
        int flags = StatusBarManager.DISABLE_NONE;

        // TODO (b/155663717) After restart, status bar will not properly hide home button
        //  unless disable is called to show un-hide it once first
        if (forceClearFlags) {
            mStatusBarManager.disable(flags);
        }

        if (forceHideHomeRecentsButtons || isShowingAndNotOccluded()) {
            if (!mShowHomeOverLockscreen || !mInGestureNavigationMode) {
                flags |= StatusBarManager.DISABLE_HOME;
            }
            flags |= StatusBarManager.DISABLE_RECENT;
        }

        if (DEBUG) {
            Log.d(TAG, "adjustStatusBarLocked: mShowing=" + mShowing + " mOccluded=" + mOccluded
                  + " isSecure=" + isSecure() + " force=" + forceHideHomeRecentsButtons
                  +  " --> flags=0x" + Integer.toHexString(flags));
        }
        // Clear the disabled flag
        mStatusBarManager.disable(flags);
    }
}
```

Clear the status bar's disable flags by calling `mStatusBarManager.disable(flags)`.

Solution:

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
