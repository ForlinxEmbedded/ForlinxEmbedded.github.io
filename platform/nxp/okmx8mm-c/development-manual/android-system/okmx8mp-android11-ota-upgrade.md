# OKMX8MP Android 11 OTA Upgrade

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

> **Note:** Verified on the OKMX8MP / OKMX8MM platform. Other platforms and systems may refer to it and make adjustments as needed.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/02/2025 | V1.0 | Initial Version |

## Overview

This document describes how to perform an OTA system upgrade on the OKMX8MP Android 11 system.

## 2.1 Building a Complete Update Package

+ **Note: The following operations must be based on the initial source tree, that is, the first version of the source when you start using OTA.**
1. Enter the corresponding source path:

```plain
forlinx@ubuntu:~$ cd imx8mp/OK8MP-android-source/
forlinx@ubuntu:~/imx8mp/OK8MP-android-source$
```

2. Configure the environment:

```plain
forlinx@ubuntu:~/imx8mp/OK8MP-android-source$ source env.sh
forlinx@ubuntu:~/imx8mp/OK8MP-android-source$ source build/envsetup.sh
forlinx@ubuntu:~/imx8mp/OK8MP-android-source$ lunch evk_8mp-userdebug
============================================
PLATFORM_VERSION_CODENAME=REL
PLATFORM_VERSION=11
TARGET_PRODUCT=evk_8mp
TARGET_BUILD_VARIANT=userdebug
TARGET_BUILD_TYPE=release
TARGET_ARCH=arm64
TARGET_ARCH_VARIANT=armv8-a
TARGET_CPU_VARIANT=cortex-a53
TARGET_2ND_ARCH=arm
TARGET_2ND_ARCH_VARIANT=armv7-a-neon
TARGET_2ND_CPU_VARIANT=cortex-a9
HOST_ARCH=x86_64
HOST_2ND_ARCH=x86
HOST_OS=linux
HOST_OS_EXTRA=Linux-5.4.0-150-generic-x86_64-Ubuntu-18.04.4-LTS
HOST_CROSS_OS=windows
HOST_CROSS_ARCH=x86
HOST_CROSS_2ND_ARCH=x86_64
HOST_BUILD_TYPE=release
BUILD_ID=RQ1A.201205.003
OUT_DIR=out
PRODUCT_SOONG_NAMESPACES=device/generic/goldfish device/generic/goldfish-opengl external/mesa3d vendor/nxp-opensource/imx/power hardware/google/pixel vendor/partner_gms hardware/google/camera vendor/nxp-opensource/imx/camera
============================================
```

3. Start building:

```plain
forlinx@ubuntu:~/imx8mp/OK8MP-android-source$ ./imx-make.sh kernel -j4
make: Entering directory '/home/forlinx/imx8mp/R3_6.28/OK8MP-android-source'
/home/forlinx/imx8mp/R3_6.28/OK8MP-android-source/device/nxp/common/build/uboot.mk:74: *** shell env AARCH64_GCC_CROSS_COMPILE is not set.  Stop.
make: Leaving directory '/home/forlinx/imx8mp/R3_6.28/OK8MP-android-source'
forlinx@ubuntu:~/imx8mp/OK8MP-android-source$ make otapackage -j4
============================================
PLATFORM_VERSION_CODENAME=REL
PLATFORM_VERSION=11
TARGET_PRODUCT=evk_8mp
TARGET_BUILD_VARIANT=userdebug
TARGET_BUILD_TYPE=release
TARGET_ARCH=arm64
TARGET_ARCH_VARIANT=armv8-a
TARGET_CPU_VARIANT=cortex-a53
TARGET_2ND_ARCH=arm
TARGET_2ND_ARCH_VARIANT=armv7-a-neon
TARGET_2ND_CPU_VARIANT=cortex-a9
HOST_ARCH=x86_64
HOST_2ND_ARCH=x86
HOST_OS=linux
HOST_OS_EXTRA=Linux-5.4.0-150-generic-x86_64-Ubuntu-18.04.4-LTS
HOST_CROSS_OS=windows
HOST_CROSS_ARCH=x86
HOST_CROSS_2ND_ARCH=x86_64
HOST_BUILD_TYPE=release
BUILD_ID=RQ1A.201205.003
OUT_DIR=out
PRODUCT_SOONG_NAMESPACES=device/generic/goldfish device/generic/goldfish-opengl external/mesa3d vendor/nxp-opensource/imx/power hardware/google/pixel vendor/partner_gms hardware/google/camera vendor/nxp-opensource/imx/camera
============================================
[……]
#### build completed successfully (13:07 (mm:ss)) ####

```

After the build completes, `evk_8mp-ota-eng.forlinx.zip` is generated under `out/target/product/evk_8mp/`. This is the archive required for a full OTA upgrade.

```plain
forlinx@ubuntu:~/imx8mp/OK8MP-android-source$ cd out/target/product/evk_8mp/
forlinx@ubuntu:~/imx8mp/OK8MP-android-source/out/target/product/evk_8mp$ ls evk*
evk_8mp-ota-eng.forlinx.zip
```

`evk_8mp-target_files-eng.forlinx.zip` is also generated under `out/target/product/evk_8mp/obj/PACKAGING/target_files_intermediates/`. This is the first archive used to generate an incremental OTA package.

```plain
forlinx@ubuntu:~/imx8mp/OK8MP-android-source$ cd out/target/product/evk_8mp/obj/PACKAGING/target_files_intermediates/
forlinx@ubuntu:~/imx8mp/OK8MP-android-source/out/target/product/evk_8mp/obj/PACKAGING/target_files_intermediates$ ls
evk_8mp-target_files-eng.forlinx    evk_8mp-target_files-eng.forlinx.zip
evk_8mp-target_files-eng.forlinx.zip.list
```

4. Back up `evk_8mp-ota-eng.forlinx.zip` and rename it to `full-ota_v1.0.zip`:

```plain
forlinx@ubuntu:~/imx8mp/OK8MP-android-source/out/target/product/evk_8mp$ cp evk_8mp-ota-eng.forlinx.zip full-ota_v1.0.zip
forlinx@ubuntu:~/imx8mp/OK8MP-android-source/out/target/product/evk_8mp$ ls full*
full-ota_v1.0.zip
```

Back up `evk_8mp-target_files-eng.forlinx.zip` and rename it to `target_files_v1.0.zip`:

```plain
forlinx@ubuntu:~/imx8mp/OK8MP-android-source/out/target/product/evk_8mp/obj/PACKAGING/target_files_intermediates$ cp evk_8mp-target_files-eng.forlinx.zip target_files_v1.0.zip
forlinx@ubuntu:~/imx8mp/OK8MP-android-source/out/target/product/evk_8mp/obj/PACKAGING/target_files_intermediates$ ls
evk_8mp-target_files-eng.forlinx           evk_8mp-target_files-eng.forlinx.zip
evk_8mp-target_files-eng.forlinx.zip.list     target_files_v1.0.zip
```

## 2.2 Building Target Files

**Note: Modify the source as needed, then perform the following operations and rename the newly generated `evk_8mp-target_files-eng.forlinx.zip` to `target_files_v2.0.zip`.**

1. Set up the environment variables, same as step 2 in 2.1.
2. Start building:

```plain
forlinx@ubuntu:~/imx8mp/OK8MP-android-source$ ./imx-make.sh kernel -j4
make: Entering directory '/home/forlinx/imx8mp/OK8MP-android-source'
Merging KERNEL config srcs: /home/forlinx/imx8mp/OK8MP-android-source/vendor/nxp-opensource/kernel_imx/arch/arm64/configs/gki_defconfig /home/forlinx/imx8mp/OK8MP-android-source/device/nxp/imx8m/evk_8mp/android_addition_defconfig /home/forlinx/imx8mp/OK8MP-android-source/vendor/nxp-opensource/kernel_imx/arch/arm64/configs/imx8mp_gki.fragment
[……]
forlinx@ubuntu:~/imx8mp/OK8MP-android-source$ make target-files-package -j4
============================================
PLATFORM_VERSION_CODENAME=REL
PLATFORM_VERSION=11
TARGET_PRODUCT=evk_8mp
TARGET_BUILD_VARIANT=userdebug
TARGET_BUILD_TYPE=release
TARGET_ARCH=arm64
TARGET_ARCH_VARIANT=armv8-a
TARGET_CPU_VARIANT=cortex-a53
TARGET_2ND_ARCH=arm
TARGET_2ND_ARCH_VARIANT=armv7-a-neon
TARGET_2ND_CPU_VARIANT=cortex-a9
HOST_ARCH=x86_64
HOST_2ND_ARCH=x86
HOST_OS=linux
HOST_OS_EXTRA=Linux-5.4.0-150-generic-x86_64-Ubuntu-18.04.4-LTS
HOST_CROSS_OS=windows
HOST_CROSS_ARCH=x86
HOST_CROSS_2ND_ARCH=x86_64
HOST_BUILD_TYPE=release
BUILD_ID=RQ1A.201205.003
OUT_DIR=out
PRODUCT_SOONG_NAMESPACES=device/generic/goldfish device/generic/goldfish-opengl external/mesa3d vendor/nxp-opensource/imx/power hardware/google/pixel vendor/partner_gms hardware/google/camera vendor/nxp-opensource/imx/camera
============================================
[……]
#### build completed successfully (13:07 (mm:ss)) ####

```

After the build completes, a new `evk_8mp-target_files-eng.forlinx.zip` is generated under `out/target/product/evk_8mp/obj/PACKAGING/target_files_intermediates/`. This is the second archive used to generate an incremental OTA package.

```plain
forlinx@ubuntu:~/imx8mp/OK8MP-android-source$ cd out/target/product/evk_8mp/obj/PACKAGING/target_files_intermediates/
forlinx@ubuntu:~/imx8mp/OK8MP-android-source/out/target/product/evk_8mp/obj/PACKAGING/target_files_intermediates$ ls
evk_8mp-target_files-eng.forlinx           evk_8mp-target_files-eng.forlinx.zip
evk_8mp-target_files-eng.forlinx.zip.list     target_files_v1.0.zip
```

3. Back up the new `evk_8mp-target_files-eng.forlinx.zip` and rename it to `target_files_v2.0.zip`:

```plain
forlinx@ubuntu:~/imx8mp/OK8MP-android-source/out/target/product/evk_8mp/obj/PACKAGING/target_files_intermediates$ cp evk_8mp-target_files-eng.forlinx.zip target_files_v2.0.zip
forlinx@ubuntu:~/imx8mp/OK8MP-android-source/out/target/product/evk_8mp/obj/PACKAGING/target_files_intermediates$ ls
evk_8mp-target_files-eng.forlinx           evk_8mp-target_files-eng.forlinx.zip
evk_8mp-target_files-eng.forlinx.zip.list     target_files_v1.0.zip
target_files_v2.0.zip
```

## 2.3 Upgrading with the Full Package

+ **Note: The update package is copied from board storage (via a USB drive).**
+ **After flashing an image to the board, you must first perform one full-package upgrade using a `full-ota_v*.zip` matching or very close to the flashed image before incremental upgrades will work properly.**

### 2.3.1 Full Package Upgrade Procedure

1. Copy `full-ota_v1.0.zip` to a USB drive and extract it to obtain `payload.bin` and `payload_properties.txt`.
2. Insert the USB drive into the development board. The USB mount path is under `/mnt/media_rw/` with a random directory name; here it is `CA35-A916` (actual name depends on the drive).
3. Copy `payload.bin` and `payload_properties.txt` to `/data/ota_package` on the board:

```plain
evk_8mp:/ $ su
evk_8mp:/ # cd /data/ota_package/
evk_8mp:/data/ota_package # cp /mnt/media_rw/CA35-A916/full-ota_v1.0/payload* ./
evk_8mp:/data/ota_package # ls
payload.bin  payload_properties.txt
```

4. Check the contents of `payload_properties.txt`:

```plain
evk_8mp:/data/ota_package # cat payload_properties.txt
FILE_HASH=isiQeegRKyOdi9/aazwQjrZWRAIbB1Nyj1WdZ22L3Pk=
FILE_SIZE=555766395
METADATA_HASH=p0+xQATUAG7dZg/kuPaQACDdClkEOZDHoOhxx0lBEuA=
METADATA_SIZE=56853
```

+ **Note: The contents of `payload_properties.txt` differ between builds; use the actual values queried.**
1. Enter the following command on the debug serial port to start the update:

```plain
evk_8mp:/ # update_engine_client --payload=file:///data/ota_package/payload.bin --update --headers="FILE_HASH=isiQeegRKyOdi9/aazwQjrZWRAIbB1Nyj1WdZ22L3Pk=
FILE_SIZE=555766395
METADATA_HASH=p0+xQATUAG7dZg/kuPaQACDdClkEOZDHoOhxx0lBEuA=
METADATA_SIZE=56853"
```

+ **Notes:**
+ **`--payload` specifies the update file; `/data/ota_package/payload.bin` is its path.**
+ **`--headers` contains the update file information obtained from `payload_properties.txt`.**
+ **Note: When entering the command, values such as `FILE_HASH` inside the double quotes must be on separate lines. The system executes the command automatically after seeing the backtick, and do not add spaces after any value, otherwise parsing will fail.**
2. After entering the command, `update_engine_client` upgrades automatically in the background. Check progress with the following command:

```plain
evk_8mp:/ # logcat -s update_engine
[……]
08-08 16:38:33.926   569   569 I update_engine: [INFO:update_attempter_android.cc(535)] Update successfully applied, waiting to reboot.
[……]
```

Seeing the information above means the upgrade is complete; reboot the development board to switch to the new system.

### 2.3.2 Errors and Solutions

1. `[0816/113702.725994:ERROR:update_engine_client_android.cc(164)] Found a positional argument 'headers=FILE_HASH=...'`

**Solution:** Applying a full update package directly on an arbitrary image produces this error. Flash the exact image version used to generate `full-ota_v1.0.zip` onto the board before applying the full update package.

## 2.4 Upgrading with an Incremental Package

+ **Note: Make sure a full-package upgrade has been completed successfully before using an incremental upgrade.**

### 2.4.1 Notes on Incremental Upgrades

An incremental upgrade applies between two target files, replacing only the differences between them. Target files generated from the same code differ each time. For example, with code commit A, running the target-files generation command multiple times produces A1, A2, and A3; after modifying the code to B, running it produces B1. If the board currently runs the same build as target files A1, an incremental package generated from A1 and B1 succeeds, whereas packages from A2/A3 and B1 fail because **partition hash verification fails**.

Incremental upgrades often fail for this reason. The system must match the old target files used to generate the incremental package. Because the system is installed from an image, partition hashes differ from the generated target files, so the first upgrade must be a full-package upgrade, and its corresponding target file must be kept as the base for the next incremental upgrade; each subsequent target file must likewise be kept as the base for the following incremental upgrade. If the system hash no longer matches what the incremental package expects, perform a full upgrade to re-establish the correspondence.

Therefore all our incremental upgrade tests are performed after completing one full upgrade.

### 2.4.2 Building the Incremental Update Package

+ **Note: An incremental update package contains only the encoded differences between two files and can be installed only on devices running the old or source version used when building the package. Before building it, build two target files:**
+ **The old package already applied on the device, e.g. `target_files_v1.0.zip` saved above;**
+ **The latest package to be applied on the device, e.g. `target_files_v2.0.zip` saved above.**
1. In the Android environment, run the following command to generate the incremental package:

```plain
forlinx@ubuntu:~/imx8mp/R3_6.28/OK8MP-android-source$ cp out/target/product/evk_8mp/obj/PACKAGING/target_files_intermediates/target_files_v* ./
forlinx@ubuntu:~/imx8mp/OK8MP-android-source$ out/host/linux-x86/bin/ota_from_target_files -i target_files_v1.0.zip target_files_v2.0.zip incremental-ota.zip
```

+ **Note: Copy `target_files_v1.0.zip` and `target_files_v2.0.zip` into the `OK8MP-android-source` directory first; otherwise the command will fail.**

`incremental-ota.zip` is the incremental package used for the upgrade.

### 2.4.3 Incremental Upgrade Procedure

The procedure is the same as the full-package upgrade; follow 2.3.1.

+ **Note: The archive used for the full upgrade is `full-ota_v1.0.zip`;**

**the archive used for the incremental upgrade is `incremental-ota.zip`.**

### 2.4.4 Errors and Solutions

1. If an incremental upgrade does not succeed, check `logcat -s update_engine` for `Update successfully applied, waiting to reboot`. If not present, check whether the log contains the information shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/android-system/okmx8mp-android11-ota-upgrade/1719646608403_8b2ada68_c7b7_4304_a029_a1455098c531.png)

**Cause:**

This message indicates that the differential upgrade failed because the old version does not match the new version, i.e. the hash mismatch mentioned in 2.4.1.

**Solutions:**

1. Check whether a full-package upgrade and reboot were completed before the incremental upgrade; if not, perform a full upgrade with `full-ota_v1.0.zip` first.
2. Check the incremental package generation process and make sure `target_files_v1.0.zip` used to create `incremental-ota.zip` was created with `make otapackage -j4` together with `full-ota_v1.0.zip`.
3. If the upgrade still fails, follow 2.1 again to generate `full-ota_v2.0.zip` from the modified source and perform a full-package upgrade.
