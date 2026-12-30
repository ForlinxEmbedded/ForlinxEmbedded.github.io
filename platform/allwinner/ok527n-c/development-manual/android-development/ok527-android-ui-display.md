# OK527 Android UI Display

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OK527 platforms running Android 13. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

Date: 28/08/2025

## Replacing the Boot Logo and Boot Animation

This test is based on the OK527-C Android 13 user documentation. At boot, the screen display consists of a static logo and a boot animation; the static logo is shared by U-Boot and the kernel.

### Replacing the Static Logo

For the logo image, T527 defaults to 720x480 resolution; on displays with higher resolution, black bars fill the surrounding area. You can choose a larger image, for example 1280x800 for an LVDS panel. Note that the image must be named `bootlogo.bmp` and have a color depth of 24 bits.

Replace `longan/device/config/chips/t527/boot-resource/boot-resource/bootlogo.bmp` in the source tree with your image, then rebuild following the compilation manual.

If your image displays abnormally, try recreating it with another tool.

### Replacing the Boot Animation

The Android boot animation is a ZIP archive. Create frame-by-frame `.png` images using a tool and package them into a ZIP file, then locate the ZIP in the source tree. Extract `device/softwinner/saturn/okt527/media/bootanimation/bootanimation.zip` on Windows to obtain `part0`, `part1`, and `desc.txt`. Animation images are stored in `part0` in named order as `1_000xx.png`, with a default resolution of 720x480, as shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok527n-c/development-manual/android-development/ok527-android-ui-display/1756347300818_b606829d_7226_4a61_a80f_9cc21d03c5e4.png)

If using images of another resolution, modify the parameters in `desc.txt`; the last frame can be placed in `part1`. Package `part0`, `part1`, and `desc.txt` using the Store compression method into a ZIP file named `bootanimation.zip`. Put the archive back into the source tree to replace the original file and build the image.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/ok527n-c/development-manual/android-development/ok527-android-ui-display/1756348055069_53059d0e_69ac_4f92_8e20_12ba4bafc7cd.png)

Flash the image and check that the boot animation has changed.

## Changing the Default Screen-Off Timeout

The default automatic screen-off timeout in Android is set to never turn off. You can change the default timeout by modifying the source code.

The source modification is shown below; the default timeout is 2147483647 milliseconds, i.e., about 24.8 days, which is effectively never. Change it to a shorter value, for example 5 minutes = 300000 milliseconds.

```text
diff --git a/device/softwinner/saturn/okt527/overlay/overlay/frameworks/base/packages/SettingsProvider/res/values/defaults.xml b/device/softwinner/saturn/okt527/overlay/overlay/frameworks/base/packages/SettingsProvider/res/values/defaults.xml
index 3e1a8f0f79..4bf1f16c68 100644
--- a/device/softwinner/saturn/okt527/overlay/overlay/frameworks/base/packages/SettingsProvider/res/values/defaults.xml
+++ b/device/softwinner/saturn/okt527/overlay/overlay/frameworks/base/packages/SettingsProvider/res/values/defaults.xml
@@ -31,7 +31,7 @@

<bool name="def_lockscreen_disabled">true</bool>

-    <integer name="def_screen_off_timeout">2147483647</integer>
+    <integer name="def_screen_off_timeout">300000</integer>

<!--
<string name="def_input_method">com.google.android.inputmethod.pinyin/.PinyinIME</string>
```

Build the image following the compilation manual, flash it, and verify that the default screen timeout in Settings is 5 minutes and the screen turns off after 5 minutes.

## Removing the Navigation Bar and Status Bar

If you do not want the system to show the top status bar and bottom navigation bar, refer to the method below.

First set the height of the status bar and navigation bar to 0, as in the patch below. `status_bar` is the status bar parameter and `navigation_bar` is the navigation bar parameter; set the default, landscape, and portrait heights to 0.

```text
diff --git a/frameworks/base/core/res/res/values/dimens.xml b/frameworks/base/core/res/res/values/dimens.xml
index 2542268a15..5627bfe75b 100644
--- a/frameworks/base/core/res/res/values/dimens.xml
+++ b/frameworks/base/core/res/res/values/dimens.xml
@@ -41,7 +41,7 @@

<!-- The default height of the status bar used in {@link SystemBarUtils#getStatusBarHeight} to
calculate the status bar height. -->
-    <dimen name="status_bar_height_default">24dp</dimen>
+    <dimen name="status_bar_height_default">0dp</dimen>
<!-- Height of the status bar.
Do not read this dimen directly. Use {@link SystemBarUtils#getStatusBarHeight} instead.
-->
@@ -49,21 +49,21 @@
<!-- Height of the status bar in portrait.
Do not read this dimen directly. Use {@link SystemBarUtils#getStatusBarHeight} instead.
-->
-    <dimen name="status_bar_height_portrait">24dp</dimen>
+    <dimen name="status_bar_height_portrait">0dp</dimen>
<!-- Height of the status bar in landscape.
Do not read this dimen directly. Use {@link SystemBarUtils#getStatusBarHeight} instead.
-->
-    <dimen name="status_bar_height_landscape">@dimen/status_bar_height_portrait</dimen>
+    <dimen name="status_bar_height_landscape">0dp</dimen>
<!-- Height of area above QQS where battery/time go.
Do not read this dimen directly. Use {@link SystemBarUtils#getQuickQsOffsetHeight} instead.
-->
<dimen name="quick_qs_offset_height">48dp</dimen>
<!-- Height of the bottom navigation / system bar. -->
-    <dimen name="navigation_bar_height">48dp</dimen>
+    <dimen name="navigation_bar_height">0dp</dimen>
<!-- Height of the bottom navigation bar in portrait; often the same as @dimen/navigation_bar_height -->
-    <dimen name="navigation_bar_height_landscape">48dp</dimen>
+    <dimen name="navigation_bar_height_landscape">0dp</dimen>
<!-- Width of the navigation bar when it is placed vertically on the screen -->
-    <dimen name="navigation_bar_width">48dp</dimen>
+    <dimen name="navigation_bar_width">0dp</dimen>
<!-- Height of the bottom taskbar not including decorations like rounded corners. -->
<dimen name="taskbar_frame_height">60dp</dimen>
<!-- How much we expand the touchable region of the status bar below the notch to catch touches
```

After the modification, the status bar and navigation bar are invisible, but the pull-down gesture can still reveal the status bar quick settings panel; an additional modification is needed.

On the lock-free screen, the pull-down status bar is controlled by the `flags` attribute in `adjustStatusBarLocked()`, which calls `mStatusBarManager.disable(flags)` to clear the status bar disable flags. Modify as in the patch below:

```text
diff --git a/frameworks/base/packages/SystemUI/src/com/android/systemui/keyguard/KeyguardViewMediator.java b/frameworks/base/packages/SystemUI/src/com/android/systemui/keyguard/KeyguardViewMediator.java
index 5c062e0883..ccc8888d79 100644
--- a/frameworks/base/packages/SystemUI/src/com/android/systemui/keyguard/KeyguardViewMediator.java
+++ b/frameworks/base/packages/SystemUI/src/com/android/systemui/keyguard/KeyguardViewMediator.java
@@ -2909,6 +2909,7 @@ public class KeyguardViewMediator implements CoreStartable, Dumpable,
                 flags |= StatusBarManager.DISABLE_RECENT;
             }

+           flags = StatusBarManager.DISABLE_EXPAND;
if (DEBUG) {
Log.d(TAG, "adjustStatusBarLocked: mShowing=" + mShowing + " mOccluded=" + mOccluded
+ " isSecure=" + isSecure() + " force=" + forceHideHomeRecentsButtons
+  " --> flags=0x" + Integer.toHexString(flags));
}

mStatusBarManager.disable(flags);
}
}
```

After the modification, the status bar options can no longer be invoked by a pull-down gesture.

## Default Screen Rotation

Taking a default 90-degree rotation as an example, make the following change to rotate the default display except for the boot logo:

```text
diff --git a/device/softwinner/saturn/okt527/device-common.mk b/device/softwinner/saturn/okt527/device-common.mk
index c3a8bf824c..9563665fa3 100644
--- a/device/softwinner/saturn/okt527/device-common.mk
+++ b/device/softwinner/saturn/okt527/device-common.mk
@@ -110,9 +110,9 @@ PRODUCT_PROPERTY_OVERRIDES += \

# set primary display orientation to 0
PRODUCT_PROPERTY_OVERRIDES += \
-    ro.surface_flinger.primary_display_orientation=ORIENTATION_0 \
-    ro.vendor.sf.rotation=0 \
-    ro.vendor.gsi_gsen_rotation=0
+    ro.surface_flinger.primary_display_orientation=ORIENTATION_90 \
+    ro.vendor.sf.rotation=90 \
+    ro.vendor.gsi_gsen_rotation=90

# vold
PRODUCT_SYSTEM_DEFAULT_PROPERTIES += \
```

After modification, touch remains in landscape by default. To adjust it, modify the touch parameters in the device tree to flip the touch coordinates.

Taking the `ft5x06` touch chip of the MIPI panel as an example, add the following two lines in `twi3_ft5x06: twi3_ft5x06@38`:

```text
touchscreen-swapped-x-y;
touchscreen-inverted-x;
```

After building, touch is synchronized with the display.
