# OK3576 6.1.75 Android 14 Quickly Building boot.img

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 12/02/2026 | V1.0 | Initial release |

## Overview

This guide describes how to quickly build `boot.img` on Android 14.

## 1. Requirement

The current build method for 76A14 kernel is as follows:

```powershell
source build/envsetup.sh;lunch ok3576_c-userdebug;./build.sh -Ku
```

It takes too long, so the build script is modified to optimize build time.

## 2. Adding the Following Patch

```diff
diff --git a/device/rockchip/common/build/rockchip/build.sh b/device/rockchip/common/build/rockchip/build.sh
index c6dcb1f09c..89dea783d5 100755
--- a/device/rockchip/common/build/rockchip/build.sh
+++ b/device/rockchip/common/build/rockchip/build.sh
@@ -15,7 +15,7 @@ usage()
     echo "       -d = huild kernel dts name                       "
     echo "       -V = build version                               "
     echo "       -J = build jobs                                  "
-
+    echo "       -L = OK3576 quick build kernel    "
     exit 1
 }

@@ -33,9 +33,9 @@ BUILD_GKI=`get_build_var BOARD_BUILD_GKI`
 KERNEL_DTS=""
 BUILD_VERSION=""
 BUILD_JOBS=`grep -c processor /proc/cpuinfo`
-
+flmk='make CROSS_COMPILE=aarch64-linux-gnu- LLVM=1 LLVM_IAS=1'
 # check pass argument
-while getopts "UCKABpouv:d:V:J:" arg
+while getopts "UCKABLpouv:d:V:J:" arg
 do
     case $arg in
         U)
@@ -84,6 +84,14 @@ do
         J)
             BUILD_JOBS=$OPTARG
             ;;
+        L)
+            echo "OK3576 quick build kernel"
+            cd kernel-6.1
+            export PATH=$ANDROID_BUILD_TOP/prebuilts/clang/host/linux-x86/clang-r487747c/bin:$PATH
+               $flmk ARCH=arm64 rockchip_defconfig android-14.config OK3576-C-android.config rk3576.config && $flmk ARCH=arm64 BOOT_IMG=../rockdev/Image-ok3576_c/boot.img OK3576-C-android.img -j32
+            echo "OK3576 build boot.img finished"
+            exit 1
+            ;;
         ?)
             usage ;;
     esac

```

Output path: `OK3576-android14-source/kernel-6.1/boot.img`. You can flash `boot.img` with RK's flashing tool or with the ADB tool as follows:

```shell
#PC
adb root && adb remount && adb push boot.img /data/ && adb shell
# Command line
cat /data/boot.img > /dev/block/by-name/boot;sync;reboot
```
