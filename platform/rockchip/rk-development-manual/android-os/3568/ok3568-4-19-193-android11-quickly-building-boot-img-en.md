# OK3568 4.19.193 Android 11 Quickly Building boot.img

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 03/02/2026 | V1.0 | Initial release |

## 1. Requirement

The current Android 11 kernel build method is `./build.sh -K; make bootimage`, which takes too long. Therefore, the build script is modified to optimize build time.

## 2. Adding the Following Patch

Note: using this patch modifies the CM358 Makefile. After flashing a quickly built `boot.img`, loading drivers may report the following error (building with `./build.sh -K; make bootimage` is not affected). **If you are debugging Wi-Fi/BT drivers, it is not recommended to use this method for debugging.** Otherwise, the following error will occur.

```shell
insmod: failed to load moal.ko: Exec format error
```

After applying the patch, run `./build.sh -L`. In testing, the second and subsequent builds complete within 1 minute.

```diff
diff --git a/build.sh b/build.sh
index aed9f94179..5def890b20 100755
--- a/build.sh
+++ b/build.sh
@@ -14,6 +14,7 @@ usage()
     echo "       -d = huild kernel dts name    "
     echo "       -V = build version    "
     echo "       -J = build jobs    "
+    echo "       -L = ok3568 quick build kernel    "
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
+            echo "ok3568 build android kernel"
+            cd kernel
+            export PATH=../prebuilts/clang/host/linux-x86/clang-r383902b/bin:$PATH
+            $flmk ARCH=arm64 OK3568-C-android_defconfig android-11.config && $flmk ARCH=arm64 BOOT_IMG=../rockdev/Image-ok3568_r/boot.img OK3568-C-android.img -j32
+            echo "ok3568 build boot.img finished"
+            exit 1
+            ;;
         ?)
             usage ;;
     esac

diff --git a/kernel/drivers/net/wireless/rockchip_wlan/cm358/Makefile b/kernel/drivers/net/wireless/rockchip_wlan/cm358/Makefile
index 22029bb643..bac8a80e5d 100644
--- a/kernel/drivers/net/wireless/rockchip_wlan/cm358/Makefile
+++ b/kernel/drivers/net/wireless/rockchip_wlan/cm358/Makefile
@@ -260,13 +260,13 @@ endif

 # add -Wno-packed-bitfield-compat when GCC version greater than 4.4
 GCC_VERSION := $(shell echo `gcc -dumpversion | cut -f1-2 -d.` \>= 4.4 | sed -e 's/\./*100+/g' | bc )
-ifeq ($(GCC_VERSION),1)
-       ccflags-y += -Wno-packed-bitfield-compat
-endif
-       ccflags-y += -Wno-stringop-overflow
-       ccflags-y += -Wno-tautological-compare
-       ccflags-y += -Wno-packed-bitfield-compat
-       ccflags-y += -Wno-stringop-truncation
+# ifeq ($(GCC_VERSION),1)
+#      ccflags-y += -Wno-packed-bitfield-compat
+# endif
+#      ccflags-y += -Wno-stringop-overflow
+#      ccflags-y += -Wno-tautological-compare
+#      ccflags-y += -Wno-packed-bitfield-compat
+#      ccflags-y += -Wno-stringop-truncation

 #############################################################################
 # Make Targets
```

Output path: `OK3568-android11-source/kernel/boot.img`. You can flash `boot.img` with RK's flashing tool or with the ADB tool as follows:

```powershell
#PC
adb root && adb remount && adb push boot.img /data/ && adb shell
# Command line
cat /data/boot.img > /dev/block/by-name/boot;sync;reboot
```
