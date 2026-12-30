# OKT507 ADB Tool (Android Application Note)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKT507-C platforms running Android 10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/07/2022 | V1.0 | Initial Version |

## Overview

This document introduces how to use the ADB tool on the OKT507-C development board; users can refer to it for operation.

## Using ADB

ADB is a commonly used tool in Android development; the OKT507 user materials Tools directory includes a resource package containing ADB and other tools.

- Path: `OKT507-C (Android) User Materials\Tools\platform-tools_v3db08f2c6889_20190708.7z`

If `adb` is not installed on your system, you can use the tool from the archive above: on 32-bit Windows, extract `platform-tools_v3db08f2c6889_20190708.7z` to `C:\Windows\System32`; on 64-bit Windows, extract it to `C:\Windows\SysWOW64`.

After installation, open a command line and enter `adb`; the following information is displayed:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-adb-tool-android-application-note/1719901819145_a4c13a36_e156_4ca2_af3b_1a981e743b73.png)

ADB requires a connection to the OKT507-C board. There are two connection methods: a Micro USB cable from OKT507 to a PC USB port, or a Wi-Fi/Ethernet ETH0 network connection. The Micro USB method is familiar and will not be repeated here; the network ADB method is described below.

1. Connect to Wi-Fi/ETH0; see Section 3.11 Wi-Fi Internet Test or Section 3.10 Ethernet Test.

2. Enable Developer Options.

Open Settings, select About Tablet, and tap Build Number repeatedly until the message "You are now a developer" appears.

Open Settings again and select System → Advanced → Developer options.

1. Enable the Network ADB debugging option.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-adb-tool-android-application-note/1719901819440_9e556893_599e_4d94_93d8_0cbb40fe4938.png)

2. Network ADB debugging test

Unplug the Micro USB cable first. In the Windows Command Prompt, enter:

```text
adb connect 192.168.1.101: 5555
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-adb-tool-android-application-note/1719901819684_119cc209_2679_44b8_b5aa_6e919e690a23.png)

Entering the shell: ![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-adb-tool-android-application-note/1719901819888_177b43be_58a1_4481_9934_e77acbe45642.png)

By default the `system` directory is mounted read-only: ![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-adb-tool-android-application-note/1719901820139_10f4f64a_0495_4aa2_a743_85a757f9dcb9.png)

To remount `system` with read-write (`rw`) permissions:

```text
adb root
adb remount
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/android-development/okt507-adb-tool-android-application-note/1719901820407_16e38dd8_6838_4011_bed8_a410c27ca672.png)

You can see that the `system` mount attribute has been successfully changed to `rw`.
