# OK3568 4.19.193 Android 11 Some Tools Not Found When a Binary Service Is in the Vendor Partition

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 08/08/2025 | V1.0 | Initial release |

## Overview

This guide describes how to resolve the issue where some tools cannot be found when a binary service is located in the vendor partition.

## 1. Symptom

The customer executes `system("pm install vendor/bin/app-debug.apk")` in the auto-start program `/vendor/bin/setupService`. The corresponding `app-debug.apk` file already exists under `/vendor/bin/`.

![Symptom screenshot](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Android_OS/3568/ok3568-4-19-193-android11-binary-service-in-vendor-partition-tools-not-found-en/1751513928884_e9c1590b_5c9a_4ec6_baf7_0eeb7d702698.png)

## 2. Cause

For services under `vendor`, the environment variable `PATH` is overridden to `/vendor/bin:/vendor/xbin`, so commands in the `system` partition cannot be recognized.

```cmake
cc_binary {
    name: "sh_vendor",
    defaults: ["sh-defaults"],
    stem: "sh",
    vendor: true,
    cflags: [
        // Additional flags for vendor variant
        "-UMKSH_DEFAULT_PROFILEDIR",
        "-UMKSHRC_PATH",
        "-UMKSH_DEFAULT_EXECSHELL",
        "-DMKSH_DEFAULT_PROFILEDIR=\"/vendor/etc\"",
        "-DMKSHRC_PATH=\"/vendor/etc/mkshrc\"",
        "-DMKSH_DEFAULT_EXECSHELL=\"/vendor/bin/sh\"",
        "-DMKSH_DEFPATH_OVERRIDE=\"/vendor/bin:/vendor/xbin\"",
    ],  
}
```

## 3. Solution

### 3.1 If Source Code Is Available, Modify the Source Code

```shell
Before calling it, you can first add the system path, for example:
system("export PATH=$PATH:/system/bin; pm install vendor/bin/app-debug.apk");
Note: the system function forks a child process. Do not run export and pm install separately; run them together.
```

### 3.2 If No Source Code Is Available, Use Symbolic Links

Simply create symbolic links in the `vendor/bin` directory that point to the corresponding files in the `system/bin` directory.

```shell
OK3568-android11-source$touch device/rockchip/rk356x/ok3568_r/ip_soft_link/ip
OK3568-android11-source$touch device/rockchip/rk356x/ok3568_r/ip_soft_link/pm
```

Source path: `device/rockchip/rk356x/ok3568_r/ip_soft_link/Android.mk`

```makefile
LOCAL_PATH := $(call my-dir)

# IP
include $(CLEAR_VARS)
LOCAL_MODULE := ip_soft_link
LOCAL_MODULE_TAGS := optional
LOCAL_MODULE_CLASS := ETC
LOCAL_SRC_FILES := ip
LOCAL_MODULE_PATH := $(TARGET_OUT_VENDOR)/bin
LOCAL_MODULE_RELATIVE_PATH :=
LOCAL_MODULE_OWNER := root
LOCAL_MODULE_GROUP := root
LOCAL_MODULE_STEM := ip
LOCAL_MODULE_EXTENSION :=

LOCAL_POST_INSTALL_CMD := \
    ln -sf /system/bin/ip $(TARGET_OUT_VENDOR)/bin/ip

include $(BUILD_PREBUILT)

# pm
include $(CLEAR_VARS)
LOCAL_MODULE := pm_soft_link
LOCAL_MODULE_TAGS := optional
LOCAL_MODULE_CLASS := ETC

LOCAL_SRC_FILES := pm

LOCAL_MODULE_PATH := $(TARGET_OUT_VENDOR)/bin
LOCAL_MODULE_RELATIVE_PATH :=

LOCAL_MODULE_OWNER := root
LOCAL_MODULE_GROUP := root
LOCAL_MODULE_STEM := pm
LOCAL_MODULE_EXTENSION :=
LOCAL_POST_INSTALL_CMD := \
    ln -sf /system/bin/pm $(TARGET_OUT_VENDOR)/bin/pm

include $(BUILD_PREBUILT)

```

Source path: `device/rockchip/rk356x/ok3568_r/ok3568_r.mk`

```diff
diff --git a/device/rockchip/rk356x/ok3568_r/ok3568_r.mk b/device/rockchip/rk356x/ok3568_r/ok3568_r.mk
index 4c868ad281..cf9bf80c79 100644
--- a/device/rockchip/rk356x/ok3568_r/ok3568_r.mk
+++ b/device/rockchip/rk356x/ok3568_r/ok3568_r.mk
@@ -57,6 +57,7 @@ PRODUCT_PACKAGES += \
     candump \
     canecho \
     cansend \
+    ip_soft_link \
+    pm_soft_link \
     cansequence

 PRODUCT_PACKAGES += \

```

### 3.3 Use Absolute Paths When Running Tools Instead of Relative Paths

```shell
/system/bin/pm install vendor/bin/app-debug.apk"
```
