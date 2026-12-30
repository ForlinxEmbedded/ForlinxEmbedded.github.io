# OKA40i ADB Application Note (Android)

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
| 14/07/2022 | V1.0 | Initial Version |

## Overview

This document introduces how to use ADB on the OKA40i-C development board; users can refer to it for operation.

## ADB Operations

ADB is a debugging tool on Android that makes it convenient to debug applications. On A40I Linux, Allwinner has ported ADB into the Linux file system, so you can use ADB to upload files and debug bugs. Detailed ADB installation steps are not described here; if needed, download the tool package online and look up how to install ADB.

After the board starts, connect the board's OTG port to a PC USB port with a data cable. Device Manager shows an Android device recognized; the actual display varies by OS, and Windows 10 is shown here.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/android-development/oka40i-android-adb/1719475185081_f464c04f_6c84_4054_affb_be898221884e.png)

**Windows operations:**

- Restart the ADB service

```text
C:\Users\Administrator>adb kill-server
C:\Users\Administrator>adb start-server
* daemon not running; starting now at tcp: 5037
* daemon started successfully
```

- List current ADB devices

```text
C:\Users\Administrator>adb devices
List of devices attached
20080411        device
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/android-development/oka40i-android-adb/1719475185394_74c35830_93b2_4a2e_aa67_4c779c91b511.png)

- Log in to the board shell with ADB

```text
C:\Users\Administrator>adb shell
a40-OKA40i_C:/ # cd /data			# after login, you can operate the development board, create a text file in the /data directory
a40-OKA40i_C:/data # touch hello.txt
a40-OKA40i_C:/data # echo hello > hello.txt
a40-OKA40i_C:/data # exit			# log out
exit
```

- Pull the created `hello.txt` to the PC

```text
C:\Users\Administrator>adb pull /data/hello.txt
/data/hello.txt: 1 file pulled. 0.0 MB/s (6 bytes in 0.001s)
C:\Users\Administrator>
```

You can see `hello.txt` under `C:\Users\Administrator` on the PC, containing the text `hello`.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/android-development/oka40i-android-adb/1719475185616_807b06f3_a0f8_44ad_b67e_63fb30644791.png)

- Upload a file from the PC to the board

Create a file on the PC under `C:\Users\Administrator`, e.g. `Hi.txt`, containing `Hi`.

```text
C:\Users\Administrator>adb push Hi.txt /data		# upload to the root directory of the development board
Hi.txt: 1 file pushed. 0.0 MB/s (2 bytes in 0.042s)

C:\Users\Administrator>adb shell								# Log in to the board
a40-OKA40i_C:/ # cd /data
a40-OKA40i_C:/data # ls -l Hi.txt
-rw-rw-rw-    1 root     root             2 Apr  8  2022 Hi.txt
a40-OKA40i_C:/data # cat Hi.txt								# View file content
Hi
a40-OKA40i_C:/data # exit
exit
C:\Users\Administrator>
```

This shows that the upload succeeded.

## Handling ADB Device Not Recognized

If the ADB service starts but `adb devices` does not recognize the device, try the following:

Open Device Manager and view the properties of the Android device.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/android-development/oka40i-android-adb/1719543212534_19d56b21_30c6_4187_b03d_435d99270961.png)

In the Details tab, view the Hardware IDs property to get the VID; in the figure, `0x1f3a` is the device ID.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/android-development/oka40i-android-adb/1719475186217_79915e75_176e_4103_b87f_54265b2c0ce7.png)

In `C:\Users\Administrator\.android` on the PC you can see the `adb_usb.ini` file; create one if it does not exist. Write `0x1f3a` into the file, and the device will be recognized.
