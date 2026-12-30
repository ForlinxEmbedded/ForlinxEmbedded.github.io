# OKA40i Audio Interface Application Note (Android)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKA40i-C platforms running Android 7.1. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 01/03/2024 | V1.0 | Initial Version |
| 01/07/2024 | V1.1 | Corrected the manual content. |

## Overview

This document introduces the audio interface on the OKA40i-C development board; users can refer to it for operation.

## A40i_Android - Compiling tinyalsa

The A40i_Android system compiles the tinyalsa library by default but does not include tools such as `tinymix`, so we need to compile them manually and add them.

### I. Full TinyALSA Build

First configure the build environment and enter the Android source path (`bluesky@b31e1aa16b2a:/home/forlinx/android/android$`).

```text
$ source build/envsetup.sh && export OUT_DIR=out && lunch 24
or
$ source ./build/envsetup.sh && lunch 24
```

Then compile with the `mmm` command:

```text
$ mmm external/tinyalsa
```

Compilation succeeds as shown in the figure.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/android-development/oka40i-android-audio-interface/1719882450648_8026baf9_4270_40ca_a08f_29cb898b2a70.png)

### II. Placing the Build Outputs in the File System

The generated files and libraries are in the following path:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/android-development/oka40i-android-audio-interface/1719882450994_bf2132c0_467f_45d7_ad11_43d220564ba1.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/android-development/oka40i-android-audio-interface/1719882451264_a3b22f07_c5cf_4be9_b084_fe0b461e83e3.png)

Among them, `libtinyalsa.so` is already in the file system and needs no further action.

#### 1. Pushing to the Device via ADB

You can push the executables from the virtual machine directly to the board: first install and start ADB.

```text
forlinx@forlinx:~$ sudo apt install adb     # install ADB
forlinx@forlinx:~$ adb start-server        	# start the ADB service
* daemon not running; starting now at tcp: 5037
* daemon started successfully
forlinx@forlinx:~$ adb devices            	# list connected devices
List of devices attached
20080411	device
```

Note that before using ADB, click the icon in the lower-right corner of the virtual machine to connect the Android device to the VM.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/android-development/oka40i-android-audio-interface/1719882451508_c012bf2d_8b5b_417a_8a42_2ab9934a2bd0.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/android-development/oka40i-android-audio-interface/1719882451816_0694f90e_8723_482e_886f_d2e438b6ae91.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/android-development/oka40i-android-audio-interface/1719882452094_b9e665d1_7fba_45fc_a97d_59ac2928e5b4.png)

Then enter the output path of the executables.

```text
# the actual path depends on where you extracted the source code
forlinx@forlinx:~$ cd android/android/out/target/product/a40-OKA40i_C/system/bin/
# remount the device read-write (requires root privileges)
forlinx@forlinx:~/android/android/out/target/product/a40-OKA40i_C/system/bin$ adb root
forlinx@forlinx:~/android/android/out/target/product/a40-OKA40i_C/system/bin$ adb remount
# push the executable to the development board with the following command
$ adb push tinyplay /system/bin/
$ adb push tinycap /system/bin/
$ adb push tinymix /system/bin/
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/android-development/oka40i-android-audio-interface/1719882452384_a491669b_c576_416d_81f1_2e60049ca511.png)

As shown in the figure, these tools now work normally on the development board.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/android-development/oka40i-android-audio-interface/1719882452581_81452dab_a512_492a_83bd_de029b5a303d.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/android-development/oka40i-android-audio-interface/1719882452911_13313fc5_1acb_41be_a5ef_6fbaa22a6582.png)

For specific usage of these commands, refer to existing application notes or online summaries.

#### 2. Building Directly into the Image

Refer to Chapter 5.3.2 Android Full Build in the Build Manual; the compiled image includes these tools in the file system.
