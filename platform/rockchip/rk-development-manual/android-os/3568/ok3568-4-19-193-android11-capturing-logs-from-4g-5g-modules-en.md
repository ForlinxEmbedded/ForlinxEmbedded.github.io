# OK3568 4.19.193 Android 11 Capturing Logs from 4G/5G Modules

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 22/08/2025 | V1.0 | Initial release |

## Overview

This guide describes how to capture logs from 4G and 5G modules.

## 1. Quectel

### 1.1 Automatic Log Capture (recommended)

To debug the Quectel RIL driver, the automatic log capture method is recommended, and the following two prerequisites must be met: SELinux is disabled, and the application library files are provided by Quectel. The detailed steps are as follows.

1. Run the following command to create a folder `/data/quectel_debug_log` in the Android system and restart the system.

```shell
adb root 
adb shell mkdir /data/quectel_debug_log 
adb shell chmod 777 /data/quectel_debug_log 
adb reboot 
```

2. If SELinux is in enforcing mode, run the following command to set it to permissive mode, and do not reboot the system (if SELinux is not in enforcing mode, skip this step).

```shell
adb root 
adb shell setenforce 0 
adb shell killall rild 
```

3. Run the following command to save the logs locally.

```shell
adb pull /data/quectel_debug_log 
```

### 1.2 Manual Log Capture

The Quectel RIL driver also supports manual log capture. The detailed steps are as follows.

2. In the Windows CMD tool, enter the following command to capture the RIL module logs.

```shell
logcat -b radio -v time > /sdcard/logcat_b_radio_v.log
```

2. In the Windows CMD tool, enter the following command to capture the Android system logs.

```shell
logcat -v time > /sdcard/logcat_v.log
```

### 1.3 Common Log Tags

The table below lists some commonly used log tags.

- `RIL` — `/hardware/ril/reference-ril/refereince-ril.c`
- `AT` — `/hardware/ril/reference-ril/atchannel.c`
- `RILD` — `/hardware/ril/rild/rild.c`
- `RILC` — `/hardware/ril/libril/ril.cpp`
- `RILB` — `/frameworks/base/telephony/java/com/android/internal/telephony/BaseCommands.java`
- `RILJ` — `/frameworks/base/telephony/java/com/android/internal/telephony/gsm/RIL.java`
- `GSM` — `/frameworks/base/telephony/java/com/android/internal/telephony/gsm/GSMPhone.java`

### 1.4 Quectel Forum

[https://forumschinese.quectel.com/t/topic/7593](https://forumschinese.quectel.com/t/topic/7593)
