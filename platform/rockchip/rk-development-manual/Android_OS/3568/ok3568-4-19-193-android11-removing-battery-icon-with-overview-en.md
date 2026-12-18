# OK3568 4.19.193 Android 11 Removing the Battery Icon

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 28/11/2024 | V1.0 | Initial release |

## Overview

This guide describes how to remove the battery icon.

## 1. Removing the Battery Icon from the Status Bar

`frameworks/base/packages/SystemUI/res/values/config.xml`

```plain
diff --git a/frameworks/base/packages/SystemUI/res/values/config.xml b/frameworks/base/packages/SystemUI/res/values/config.xml
index eedfe3129f..93ea663601 100644
--- a/frameworks/base/packages/SystemUI/res/values/config.xml
+++ b/frameworks/base/packages/SystemUI/res/values/config.xml
@@ -536,6 +536,7 @@
      -->
     <string-array name="config_statusBarIconBlackList" translatable="false">
         <item>@*android:string/status_bar_rotate</item>
+        <item>@*android:string/status_bar_battery</item>
     </string-array>
 
     <!-- A path similar to frameworks/base/core/res/res/values/config.xml
```

## 2. Removing the Battery Icon from the Drop-Down Menu

`frameworks/base/packages/SystemUI/res/layout/quick_qs_status_icons.xml`

```plain
diff --git a/frameworks/base/packages/SystemUI/res/layout/quick_qs_status_icons.xml b/frameworks/base/packages/SystemUI/res/layout/quick_qs_status_icons.xml
index 44f52efd17..cb21ad6807 100644
--- a/frameworks/base/packages/SystemUI/res/layout/quick_qs_status_icons.xml
+++ b/frameworks/base/packages/SystemUI/res/layout/quick_qs_status_icons.xml
@@ -51,6 +51,7 @@
         android:layout_height="match_parent"
         android:layout_width="wrap_content"
         systemui:textAppearance="@style/TextAppearance.QS.Status"
+        android:visibility="gone"
         android:paddingEnd="2dp" />
 
 </LinearLayout>
```

## 3. Removing the Power-Saving Mode Icon from the Quick Menu

`frameworks/base/packages/SystemUI/res/values/config.xml`

```plain
diff --git a/packages/SystemUI/res/values/config.xml b/packages/SystemUI/res/values/config.xml
index 83e09ec2ceec..1d34b8319a84 100644
--- a/packages/SystemUI/res/values/config.xml
+++ b/packages/SystemUI/res/values/config.xml
@@ -106,7 +106,7 @@
 
     <!-- The default tiles to display in QuickSettings -->
     <string name="quick_settings_tiles_default" translatable="false">
-        wifi,bt,dnd,flashlight,rotation,battery,cell,airplane,cast,screenrecord
+        wifi,bt,dnd,flashlight,rotation,cell,airplane,cast,screenrecord
     </string>
 
     <!-- The minimum number of tiles to display in QuickSettings -->
@@ -114,7 +114,7 @@
 
     <!-- Tiles native to System UI. Order should match "quick_settings_tiles_default" -->
     <string name="quick_settings_tiles_stock" translatable="false">
-        wifi,cell,battery,dnd,flashlight,rotation,bt,airplane,location,hotspot,inversion,saver,dark,work,cast,night,screenrecord,reverse
+        wifi,cell,dnd,flashlight,rotation,bt,airplane,location,hotspot,inversion,saver,dark,work,cast,night,screenrecord,reverse
     </string>
```

## 4. Removing the Battery Option from System Settings

`packages/apps/Settings/res/values/config.xml`

```plain
diff --git a/packages/apps/Settings/res/values/config.xml b/packages/apps/Settings/res/values/config.xml
index de0dcfbcb6..b928d4ae5e 100755
--- a/packages/apps/Settings/res/values/config.xml
+++ b/packages/apps/Settings/res/values/config.xml
@@ -403,7 +403,7 @@
     <bool name="config_show_top_level_accessibility">true</bool>
 
     <!-- Whether top_level_battery should be shown or not. -->
-    <bool name="config_show_top_level_battery">true</bool>
+    <bool name="config_show_top_level_battery">false</bool>
 
     <!-- Whether top_level_connected_devices should be shown or not. -->
     <bool name="config_show_top_level_connected_devices">true</bool>
```
