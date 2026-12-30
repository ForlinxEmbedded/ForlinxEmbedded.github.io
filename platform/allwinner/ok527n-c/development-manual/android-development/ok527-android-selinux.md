# OK527 Android SELinux

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OK527 platforms running Android 13. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use. Disabling SELinux permissions is generally not recommended; this note is provided so that permission-related issues can be isolated more quickly by ruling out SELinux as a cause.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

Date: 20/12/2025

## Disabling SELinux

vi ./system/core/init/selinux.cpp

```text
diff --git a/system/core/init/selinux.cpp b/system/core/init/selinux.cpp
index 9f963b8..4c10b1a 100644
--- a/system/core/init/selinux.cpp
+++ b/system/core/init/selinux.cpp
@@ -99,9 +99,8 @@ namespace android {
 namespace init {

namespace {
-
enum EnforcingStatus { SELINUX_PERMISSIVE, SELINUX_ENFORCING };
-
+__attribute__((unused))
EnforcingStatus StatusFromProperty() {
EnforcingStatus status = SELINUX_ENFORCING;

@@ -123,10 +122,13 @@ EnforcingStatus StatusFromProperty() {
}

bool IsEnforcing() {
-           if (ALLOW_PERMISSIVE_SELINUX) {
-        return StatusFromProperty() == SELINUX_ENFORCING;
+       return false;
+#if 0
+       if (ALLOW_PERMISSIVE_SELINUX) {
+       return StatusFromProperty() == SELINUX_ENFORCING;
}
return true;
+#endif
}
```

After modifying and flashing the image, check read permissions via ADB.

```text
C:\Users\root>adb shell getenforce                                                                                                        
Permissive
```
