# OK3588 5.10.66 Android 12 and 14 Fast boot.img Compilation

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 22/09/2025 | V1.0 | Initial release |

## Overview

Fast compilation of `boot.img` for OK3588 5.10.66 Android 12.

## 1. Requirement

The current Android 12 kernel compilation method takes too long, so the build script is modified to optimize compilation time.

```shell
forlinx@4d199700bc75:~/OK3588-android-source/$./forlinx.sh kernel;./forlinx.sh kernel_pack
```

## 2. Adding the Following Patch

Note that using this patch modifies the Wi-Fi Makefile. After flashing the fast-compiled `boot.img`, loading the driver may report the following error (a full build is not affected). If you are debugging the Wi-Fi driver, this method is not recommended.

```shell
insmod: failed to load moal.ko: Exec format error
```

After applying the patch, run `./build.sh -L`. In testing, the second and subsequent builds complete within 1 minute.

## 2.1 Android 12

```diff
diff --git a/build.sh b/build.sh
index a3c1173936..b2648b868f 100755
--- a/build.sh
+++ b/build.sh
@@ -14,6 +14,7 @@ usage()
     echo "       -d = huild kernel dts name    "
     echo "       -V = build version    "
     echo "       -J = build jobs    "
+    echo "       -L = ok3588 quick build kernel    "
     exit 1
 }

@@ -31,8 +32,10 @@ KERNEL_DTS=""
 BUILD_VERSION=""
 BUILD_JOBS=16

+flmk='make CROSS_COMPILE=aarch64-linux-gnu- LLVM=1 LLVM_IAS=1'
+
 # check pass argument
-while getopts "UCKABpouv:d:V:J:" arg
+while getopts "UCKABLpouv:d:V:J:" arg
 do
     case $arg in
         U)
@@ -80,6 +83,14 @@ do
         J)
             BUILD_JOBS=$OPTARG
             ;;
+        L)
+            echo "ok3588 build android kernel"
+            cd kernel-5.10
+            export PATH=../prebuilts/clang/host/linux-x86/clang-r416183b/bin:$PATH
+            $flmk ARCH=arm64 OK3588-Android_defconfig android-11.config && $flmk ARCH=arm64 BOOT_IMG=../rockdev/Image-ok3588_c/boot.img OK3588-C-Android.img -j32
+            echo "ok3588 build boot.img finished"
+            exit 1
+            ;;
         ?)
             usage ;;
     esac

diff --git a/drivers/net/wireless/rockchip_wlan/mvl88w8977/Makefile b/drivers/net/wireless/rockchip_wlan/mvl88w8977/Makefile
index 9aabb3102..08011f1a4 100644
--- a/drivers/net/wireless/rockchip_wlan/mvl88w8977/Makefile
+++ b/drivers/net/wireless/rockchip_wlan/mvl88w8977/Makefile
@@ -242,9 +242,9 @@ endif

 # add -Wno-packed-bitfield-compat when GCC version greater than 4.4
 GCC_VERSION := $(shell echo `gcc -dumpversion | cut -f1-2 -d.` \>= 4.4 | sed -e 's/\./*100+/g' | bc )
-ifeq ($(GCC_VERSION),1)
-       ccflags-y += -Wno-packed-bitfield-compat
-endif
+# ifeq ($(GCC_VERSION),1)
+#      ccflags-y += -Wno-packed-bitfield-compat
+# endif

 #############################################################################
 # Make Targets

```

## 2.2 Android 14

```diff
diff --git a/device/rockchip/common/build/rockchip/build.sh b/device/rockchip/common/build/rockchip/build.sh
index 9adb28f993..c411570aa6 100755
--- a/device/rockchip/common/build/rockchip/build.sh
+++ b/device/rockchip/common/build/rockchip/build.sh
@@ -14,6 +14,7 @@ usage()
     echo "       -d = huild kernel dts name    "
     echo "       -V = build version    "
     echo "       -J = build jobs    "
+    echo "       -L = lzr quick build kernel    "
     echo "       -S = spl-new    "
     echo "       -b = set UART baudrate (115200 or 1500000) "
     exit 1
@@ -35,9 +36,10 @@ BUILD_VERSION=""
 BUILD_JOBS=`grep -c processor /proc/cpuinfo`
 NEW_SPL=""
 UART_BAUDRATE=1500000
+flmk='make CROSS_COMPILE=aarch64-linux-gnu- LLVM=1 LLVM_IAS=1'

 # check pass argument
-while getopts "USCKABpouv:d:V:J:b:" arg
+while getopts "USCKABLpouv:d:V:J:b:" arg
 do
     case $arg in
         U)
@@ -86,6 +88,16 @@ do
         J)
             BUILD_JOBS=$OPTARG
             ;;
+
+        L)
+            echo "lzr build kernel"
+            cd kernel-6.1/
+            export PATH=../prebuilts/clang/host/linux-x86/clang-r487747c/bin:$PATH
+            $flmk ARCH=arm64 rockchip_defconfig android-14.config OK3588-C-Android.config && $flmk ARCH=arm64 BOOT_IMG=../rockdev/Image-ok3588_c/boot.img OK3588-C-Android.img -j32
+            echo "lzr build boot.img finished"
+            exit 1
+            ;;
+
         b)
             if [[ "$OPTARG" =~ ^(115200|1500000)$ ]]; then
                 UART_BAUDRATE=$OPTARG

```

The output path is `OK3588-android-source/kernel-5.10/boot.img`. You can flash `boot.img` with the RK flashing tool or use the adb tool as follows:

```shell
#PC
adb root && adb remount && adb push boot.img /data/ && adb shell
# Command line
cat /data/boot.img > /dev/block/by-name/boot;sync;reboot
```
