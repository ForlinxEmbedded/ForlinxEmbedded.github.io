# OK3568 4.19.193 Android 11 Adding a Custom System Property

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 23/12/2024 | V1.0 | Initial release |

## Overview

This guide describes how to add a custom system property.

## 1. Defining a Custom System Property

```diff
diff --git a/rockchip/rk356x/rk356x.prop b/rockchip/rk356x/rk356x.prop
index 1939f04..70c641d 100644
--- a/rockchip/rk356x/rk356x.prop
+++ b/rockchip/rk356x/rk356x.prop
@@ -3,3 +3,5 @@ ro.vendor.rk_sdk=1
 persist.sys.timezone=Asia/Shanghai
 persist.sys.language=zh
 persist.sys.country=CN
+persist.forlinx.source.ver=
```

## 2. Assigning a Value Again in a Specific Product (for Example, OK3568)

```diff
diff --git a/rockchip/rk356x/ok3568_r/ok3568_r.mk b/rockchip/rk356x/ok3568_r/ok3568_r.mk
index 430af5d..618d315 100644
--- a/rockchip/rk356x/ok3568_r/ok3568_r.mk
+++ b/rockchip/rk356x/ok3568_r/ok3568_r.mk
@@ -43,9 +43,12 @@ PRODUCT_PROPERTY_OVERRIDES += ro.sf.lcd_density=160
 PRODUCT_PROPERTY_OVERRIDES += ro.wifi.sleep.power.down=true
 PRODUCT_PROPERTY_OVERRIDES += persist.wifi.sleep.delay.ms=0
 PRODUCT_PROPERTY_OVERRIDES += persist.bt.power.down=true
+PRODUCT_PROPERTY_OVERRIDES += persist.forlinx.source.ver=R5
```

## 3. Reading and Writing the System Property from the Command Line

```powershell
#Read
getprop persist.sys.source.version
#Write
setprop persist.sys.source.version R6
```

## 4. Reading and Writing the System Property in Code

```java
import android.os.SystemProperties;

//Read
String ForlinxVer = SystemProperties.get("persist.forlinx.source.ver","");
//Write
SystemProperties.set("persist.forlinx.source.ver", "R6");
```
