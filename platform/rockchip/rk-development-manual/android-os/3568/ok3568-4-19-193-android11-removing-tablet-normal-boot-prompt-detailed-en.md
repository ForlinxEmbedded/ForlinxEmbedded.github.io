# OK3568 4.19.193 Android 11 Removing the Tablet Normal Boot Prompt

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 12/03/2025 | V1.0 | Initial release |

## Overview

This guide describes how to remove the "Tablet starting normally..." prompt at boot.

Source path: `packages/apps/Settings/res/layout/fallback_home_finishing_boot.xml`

```xml
android:text=“@android:string/android_start_title” is"Tablet starts normally"prompt
<FrameLayout
  xmlns:android="http://schemas.android.com/apk/res/android"
  android:layout_width="match_parent"
  android:layout_height="match_parent"
  android:background="#80000000"
  ...

  <TextView
    android:layout_width="wrap_content"
    android:layout_height="wrap_content"
    android:textSize="20sp"
    android:textColor="?android:attr/textColorPrimary"
    android:text="@*android:string/android_start_title"/>

  <ProgressBar
    style="@android:style/Widget.Material.ProgressBar.Horizontal"
    android:layout_width="match_parent"
    android:layout_height="wrap_content"
    android:layout_marginTop="12.75dp"
    android:colorControlActivated="?android:attr/textColorPrimary"
    android:indeterminate="true"/>

</LinearLayout>
</FrameLayout>
```

Therefore, we can remove the prompt by stopping the animation loading of this layout.

Source path: `packages/apps/Settings/src/com/android/settings/FallbackHome.java`

```diff
--- a/android/packages/apps/Settings/src/com/android/settings/FallbackHome.java
+++ b/android/packages/apps/Settings/src/com/android/settings/FallbackHome.java
@@ -49,16 +49,16 @@ public class FallbackHome extends Activity {
     private WallpaperManager mWallManager;
 
     private final Runnable mProgressTimeoutRunnable = () -> {
-        View v = getLayoutInflater().inflate(
-                R.layout.fallback_home_finishing_boot, null /* root */);
-        setContentView(v);
-        v.setAlpha(0f);
-        v.animate()
-                .alpha(1f)
-                .setDuration(500)
-                .setInterpolator(AnimationUtils.loadInterpolator(
-                        this, android.R.interpolator.fast_out_slow_in))
-                .start();
+        //View v = getLayoutInflater().inflate(
+        //        R.layout.fallback_home_finishing_boot, null /* root */);
+        //setContentView(v);
+        //v.setAlpha(0f);
+        //v.animate()
+        //        .alpha(1f)
+        //        .setDuration(500)
+        //        .setInterpolator(AnimationUtils.loadInterpolator(
+        //                this, android.R.interpolator.fast_out_slow_in))
+        //        .start();
         getWindow().addFlags(LayoutParams.FLAG_KEEP_SCREEN_ON);
     };
```
