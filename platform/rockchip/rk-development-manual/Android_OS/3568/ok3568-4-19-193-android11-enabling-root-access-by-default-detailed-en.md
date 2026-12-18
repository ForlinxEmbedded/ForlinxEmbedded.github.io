# OK3568 4.19.193 Android 11 Enabling Root Access by Default

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 30/08/2025 | V1.0 | Initial release |

## Overview

This guide describes how to enable root access by default in the system.

## 1. Adding the Following Patch

Source path: `device/rockchip/common/BoardConfig.mk`

```diff
diff --git a/rockchip/common/BoardConfig.mk b/rockchip/common/BoardConfig.mk
index d642ffd..4d99df9 100755
--- a/rockchip/common/BoardConfig.mk
+++ b/rockchip/common/BoardConfig.mk
@@ -59,7 +59,7 @@ BOARD_BOOT_HEADER_VERSION ?= 2
 BOARD_MKBOOTIMG_ARGS :=
 BOARD_PREBUILT_DTBOIMAGE ?= $(TARGET_DEVICE_DIR)/dtbo.img
 BOARD_ROCKCHIP_VIRTUAL_AB_ENABLE ?= false
-BOARD_SELINUX_ENFORCING ?= true
+BOARD_SELINUX_ENFORCING ?= false

 # Use the non-open-source parts, if they're present
 TARGET_PREBUILT_KERNEL ?= kernel/arch/arm/boot/zImage

```

Source path: `frameworks/base/core/jni/com_android_internal_os_Zygote.cpp`

```diff
diff --git a/base/core/jni/com_android_internal_os_Zygote.cpp b/base/core/jni/com_android_internal_os_Zygote.cpp
index 9eede83e2..647908164 100644
--- a/base/core/jni/com_android_internal_os_Zygote.cpp
+++ b/base/core/jni/com_android_internal_os_Zygote.cpp
@@ -656,16 +656,16 @@ static void EnableKeepCapabilities(fail_fn_t fail_fn) {
 }

 static void DropCapabilitiesBoundingSet(fail_fn_t fail_fn) {
-  for (int i = 0; prctl(PR_CAPBSET_READ, i, 0, 0, 0) >= 0; i++) {;
-    if (prctl(PR_CAPBSET_DROP, i, 0, 0, 0) == -1) {
-      if (errno == EINVAL) {
-        ALOGE("prctl(PR_CAPBSET_DROP) failed with EINVAL. Please verify "
-              "your kernel is compiled with file capabilities support");
-      } else {
-        fail_fn(CREATE_ERROR("prctl(PR_CAPBSET_DROP, %d) failed: %s", i, strerror(errno)));
-      }
-    }
-  }
+  // for (int i = 0; prctl(PR_CAPBSET_READ, i, 0, 0, 0) >= 0; i++) {;
+  //   if (prctl(PR_CAPBSET_DROP, i, 0, 0, 0) == -1) {
+  //     if (errno == EINVAL) {
+  //       ALOGE("prctl(PR_CAPBSET_DROP) failed with EINVAL. Please verify "
+  //             "your kernel is compiled with file capabilities support");
+  //     } else {
+  //       fail_fn(CREATE_ERROR("prctl(PR_CAPBSET_DROP, %d) failed: %s", i, strerror(errno)));
+  //     }
+  //   }
+  // }
 }
```

Source path: `system/core/libcutils/fs_config.cpp`

```diff
diff --git a/core/libcutils/fs_config.cpp b/core/libcutils/fs_config.cpp
index 5805a4d..f3ffbea 100644
--- a/core/libcutils/fs_config.cpp
+++ b/core/libcutils/fs_config.cpp
@@ -188,7 +188,8 @@ static const struct fs_path_config android_files[] = {
     // the following two files are INTENTIONALLY set-uid, but they
     // are NOT included on user builds.
     { 06755, AID_ROOT,      AID_ROOT,      0, "system/xbin/procmem" },
-    { 04750, AID_ROOT,      AID_SHELL,     0, "system/xbin/su" },
+    // { 04750, AID_ROOT,      AID_SHELL,     0, "system/xbin/su" },
+    { 06755, AID_ROOT,      AID_SHELL,     0, "system/xbin/su" },

     // the following files have enhanced capabilities and ARE included
     // in user builds.
```

Source path: `system/extras/su/su.cpp`

```diff
diff --git a/extras/su/su.cpp b/extras/su/su.cpp
index 1a1ab6b..5237f54 100644
--- a/extras/su/su.cpp
+++ b/extras/su/su.cpp
@@ -80,8 +80,8 @@ void extract_uidgids(const char* uidgids, uid_t* uid, gid_t* gid, gid_t* gids, i
 }

 int main(int argc, char** argv) {
-    uid_t current_uid = getuid();
-    if (current_uid != AID_ROOT && current_uid != AID_SHELL) error(1, 0, "not allowed");
+    // uid_t current_uid = getuid();
+    // if (current_uid != AID_ROOT && current_uid != AID_SHELL) error(1, 0, "not allowed");

     // Handle -h and --help.
     ++argv;
```

Source path: `kernel/security/commoncap.c`

```diff
diff --git a/security/commoncap.c b/security/commoncap.c
index 876cfe01d..1188c148b 100644
--- a/security/commoncap.c
+++ b/security/commoncap.c
@@ -1167,10 +1167,10 @@ static int cap_prctl_drop(unsigned long cap)
 {
        struct cred *new;

-       if (!ns_capable(current_user_ns(), CAP_SETPCAP))
-               return -EPERM;
-       if (!cap_valid(cap))
-               return -EINVAL;
+       // if (!ns_capable(current_user_ns(), CAP_SETPCAP))
+       //      return -EPERM;
+       // if (!cap_valid(cap))
+       //      return -EINVAL;

        new = prepare_creds();
        if (!new)

```
