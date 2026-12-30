# OKA40i ADB Application Note

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKA40i-C platforms running Linux 3.10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 12/03/2021 | V1.0 | Initial Version |

## Overview

This document introduces how to use ADB on the OKA40i-C development board; users can refer to it for operation.

## ADB Operations

ADB is a debugging tool on Android that makes it convenient to debug applications. On A40I Linux, Allwinner has ported ADB into the Linux file system, so you can use ADB to upload files and debug bugs. Detailed ADB installation steps are not described here; if needed, download the tool package online and look up how to install ADB.

After the board starts, connect the board's OTG port to a PC USB port with a data cable. Device Manager shows an Android device recognized; the actual display varies by OS, and Windows 10 is shown here.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719456858163-5d437a0d-591f-4c45-85f0-ad78a8a8b634.png)

**Windows operations:**

- Restart the ADB service

```text
C:\Users\Administrator>adb kill-server
C:\Users\Administrator>adb start-server
* daemon not running; starting now at tcp:5037
* daemon started successfully
```

- List current ADB devices

```text
C:\Users\Administrator>adb devices
List of devices attached
```

**20080411 device**

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719456858373-6596af4e-13ac-40ac-a9f0-cc8803da5e7b.png)

- Log in to the board shell with ADB

```text
C:\Users\Administrator>adb shell
sh-4.3# pwd		# after login, you can operate the development board，create a text file in the root directory
/
sh-4.3# touch hello.txt
sh-4.3# echo hello > hello.txt
sh-4.3# exit		# log out
exit
```

- Pull the created `hello.txt` to the PC

```text
C:\Users\Administrator>adb pull /hello.txt
/hello.txt: 1 file pulled. 0.0 MB/s (6 bytes in 0.001s)
C:\Users\Administrator>
```

You can see `hello.txt` under `C:\Users\Administrator` on the PC, containing the text `hello`.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719456858605-e9c0babf-094b-449d-846d-706c58c0991e.png)

- Upload a file from the PC to the board

Create a file on the PC under `C:\Users\Administrator`, e.g. `Hi.txt`, containing `Hi`.

```text
C:\Users\Administrator>adb push Hi.txt /		# upload to the root directory of the development board
Hi.txt: 1 file pushed. 0.0 MB/s (2 bytes in 0.042s)

C:\Users\Administrator>adb shell			# Log in to the board
sh-4.3# ls -l Hi.txt
-rw-rw-rw-    1 root     root             2 Apr  8  2022 Hi.txt
sh-4.3# cat Hi.txt						# View file content
Hi
sh-4.3# exit
exit
C:\Users\Administrator>
```

This shows that the upload succeeded.

## Handling ADB Device Not Recognized

If the ADB service starts but `adb devices` does not recognize the device, try the following:

Open Device Manager and view the properties of the Android device.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719466906756-d6199487-d991-4560-a5a5-19b29f3dd334.png)

In the Details tab, view the Hardware IDs property to get the VID; in the figure, `0x1f3a` is the device ID.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719456859263-6a935c19-d5d1-47bc-9e5b-8bab305dde45.png)

In `C:\Users\Administrator\.android` on the PC you can see the `adb_usb.ini` file; create one if it does not exist. Write `0x1f3a` into the file, and the device will be recognized.
