# OKMX6ULx Linux 4.1.15 Using RTC

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Linux 4.1.15 operating system on the Forlinx OKMX6ULL platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/02/2022 | V1.0 | Initial Version |
| 09/12/2024 | V2.0 | Restructured the document; added NTP time synchronization and an introduction to system time |

## Overview

This document describes how to operate the system time and RTC on OKMX6ULx series development boards. Users can follow this document to perform the operations.

## 1. Introduction to RTC

### 1.1 What Is RTC

**RTC (Real Time Clock)** is an electronic device that outputs the actual time like a clock. In simple terms, an RTC is a 32-bit timer that increments once every second. Modifying the timer value changes the time and date. To prevent the RTC time from being lost when power is off, a coin-cell battery is normally used to power the RTC separately.

However, the time shown in the lower-right corner of a PC or returned by `date` under Linux is not the RTC time. While the system is running, a high-precision register on the chip is used as the system time base. To avoid drift after long runtime and loss of system time after power-off, the system reads the time from the hardware RTC at every boot as the system time.

## 2. Internal RTC vs. External RTC

### 2.1 Setting the Time

#### 2.1.1 Setting the System Time

The `date` command can read/write the current system time and display the time zone. Common operations are as follows:

1. View the time

```text
root@fl-imx6ull:~# date
Thu Sep 21 04:43:03 UTC 2017
```

2. View the time zone

```text
root@fl-imx6ull:~# date -R
Thu, 21 Sep 2017 12:45:37 +0800
```

3. Set the time

Because the eMMC and NAND versions of the SoM use different file systems, the commands for setting the time differ slightly, as shown below:

```text
root@fl-imx6ull:~# date -s "20240531 12:00:00"
Fri May 31 12:00:00 UTC 2024
```

```text
root@fl-imx6ull:~# date -u 053112002024
Fri May 31 12:00:00 UTC 2024
```

#### 2.1.2 Setting the RTC Time

The `hwclock` command writes the system time to the RTC or reads the RTC time as the system time. Common operations are as follows:

Read the RTC time

```text
root@fl-imx6ull:~# hwclock -r
Thu Sep 21 04:47:03 2017  0.000000 seconds
```

Write the RTC time

```text
root@fl-imx6ull:~# date
Thu Sep 21 12:52:51 HKT 2017
root@fl-imx6ull:~# hwclock -wu
root@fl-imx6ull:~# hwclock -r
Thu Sep 21 04:52:56 2017  0.000000 seconds
```

> **Note:** If UTC is enabled and the time zone is changed, use `hwclock -wu`.

For more operations, refer to the help manual.

```text
root@fl-imx6ull:~# hwclock --help
BusyBox v1.24.1 (2021-05-11 07:08:30 UTC) multi-call binary.

Usage: hwclock [-r|--show] [-s|--hctosys] [-w|--systohc] [-t|--systz] [-l|--localtime] [-u|--utc] [-f|--rtc FILE]
```

#### 2.1.3 Network Time Synchronization

```text
root@fl-imx6ull:~# ntpdate cn.pool.ntp.org
```

#### 2.1.4 Time Synchronization Procedure

1. For devices with Internet access: NTP synchronization → write to RTC

```text
root@fl-imx6ull:~# ntpdate cn.pool.ntp.org
...
root@fl-imx6ull:~# hwclock -wu
```

2. For devices on a LAN only: manual time setting → write to RTC

```text
root@fl-imx6ull:~# date -s "20240531 12:00:00"
Fri May 31 12:00:00 UTC 2024
root@fl-imx6ull:~# hwclock -wu
```

### 2. 2 Setting the Time Zone

```text
root@fl-imx6ull:~# rm /etc/localtime
root@fl-imx6ull:~# ln -s /usr/share/zoneinfo/Asia/Hong_Kong /etc/localtime
```

> **Note:** The console version of the file system does not contain this file. An archive of time zone files is provided in the attachments; extract it directly to the root directory.

## 3. System Time Setup During Boot

### 3.1 System Time Setup Flow

+ During boot, read the RTC time, compare it with the system timestamp, and take the later time as the system time.
+ If UTC is enabled, the system converts the time read from the RTC (or the timestamp) to the current time zone and uses it as the system time.
+ When `reboot` is executed, write the current system time to the system timestamp. At the next boot, compare it with the RTC time, so that even if the RTC time is wrong, the system time stays close to the time at the last reboot.

### 3.2 Script Analysis

#### 3.2.1 S55bootmisc.sh

```text
#
# This is as good a place as any for a sanity check

#
# Set the system clock from hardware clock

# If the timestamp is more recent than the current time,

# use the timestamp instead.

test -x /etc/init.d/hwclock.sh && /etc/init.d/hwclock.sh start
if test -e /etc/timestamp
then
        SYSTEMDATE=`date -u +%4Y%2m%2d%2H%2M%2S`
        read TIMESTAMP < /etc/timestamp
        if [ ${TIMESTAMP} -gt $SYSTEMDATE ]; then
                # format the timestamp as date expects it (2m2d2H2M4Y.2S)
                TS_YR=${TIMESTAMP%??????????}
                TS_SEC=${TIMESTAMP#????????????}
                TS_FIRST12=${TIMESTAMP%??}
                TS_MIDDLE8=${TS_FIRST12#????}
                date -u ${TS_MIDDLE8}${TS_YR}.${TS_SEC}
                test -x /etc/init.d/hwclock.sh && /etc/init.d/hwclock.sh stop
        fi
fi
```

The main purpose of this part is:

+ Call `/etc/init.d/hwclock.sh` with the parameter `start`.
+ Read the timestamp `/etc/timestamp` and compare it with the current system time. If the timestamp is later, set the timestamp time as the system time with `date`, then call `/etc/init.d/hwclock.sh` again with the parameter `stop`.

#### 3.2.2 hwclock.sh

```text
......
[ "$UTC" = "yes" ] && tz="--utc" || tz="--localtime"
case "$1" in
        start)
......
        if [ "$HWCLOCKACCESS" != no ]
        then
            if [ -z "$TZ" ]
            then
                       hwclock $tz --hctosys
            else
               TZ="$TZ" hwclock $tz --hctosys
            fi
        fi
......
        stop|restart|reload|force-reload)
......
        if [ "$HWCLOCKACCESS" != no ]
        then
            hwclock $tz --systohc
        fi
        if [ "$VERBOSE" != no ]
        then
            echo "Hardware Clock updated to `date`."
        fi
                exit 0
                ;;
......
```

The main purpose of this part is as follows:

+ When UTC is enabled, set the `tz` variable to `"--utc"`; otherwise set it to `"--localtime"`.
+ When the parameter is `start`, execute `hwclock $tz --hctosys` to synchronize hardware time to system time:
    - If `$UTC` is `yes`, the time read is treated as UTC; otherwise it is treated as localtime.
    - The difference matters: if the system treats the read time as UTC, it adjusts it according to the time zone pointed to by `/etc/localtime`. For example, in UTC+8, adding `--utc` makes the system add 8 hours to the read time. Without `--utc`, or with `--localtime`, the system treats the read time as the current local time and makes no adjustment.
    - Note that `hwclock -w` writes the system time by default; it writes the current system time to the RTC.
    - `hwclock -wu` writes UTC time by default. In UTC+8, `hwclock -wu` subtracts 8 hours from the current system time before writing it to the RTC.
+ When the parameter is `stop`, execute `hwclock $tz --systohc` to write the system time to the hardware RTC:
    - This branch is entered when the timestamp is later, as mentioned above.
    - If `$UTC` is `yes`, the time to be written is treated as UTC; otherwise it is treated as localtime.
    - With `--utc`, the system adjusts the time obtained from `date` before writing it to the hardware RTC; otherwise it writes the time directly. In UTC+8, adding `--utc` subtracts 8 hours before writing to the RTC. Without `--utc`, or with `--localtime`, the current system time is written directly to the hardware RTC.

**Note: hctosys stands for hardware clock to system; systohc stands for system to hardware clock.**

#### 3.3.3 timestamp

```text
date -u +%4Y%2m%2d%2H%2M%2S 2>/dev/null > /etc/timestamp
```

When the `reboot` command is called, this script writes the current system time to the timestamp. Thus, even if the RTC time is wrong, the system time stays close to the time at the last reboot.

## 4. FAQ

### 4.1 Time Lost After Power-Off

### 4.2 External RTC Not Detected

+ If not found, check the hardware: soldering, crystal oscillator, power supply, or replace the chip.
+ If found but shown as a numeric I2C address, the driver is not loaded; check the image version to see whether an older image without PCF8563 support is used.
+ If found and shown as `UU` (unlikely), check the kernel boot log for RTC loading errors and check for hardware address conflicts.

### 4.3 Same Time After Every Reboot

**Symptom:**

The system timestamp is 31/05/2030.

```text
root@fl-imx6ull:~# cat /etc/timestamp
20300531120014
```

Set the time manually and write it to the RTC.

```text
root@fl-imx6ull:~# date -s "20240531 12:00:00"
Fri May 31 12:00:00 UTC 2024
root@fl-imx6ull:~# hwclock -wu
root@fl-imx6ull:~# hwclock -r
Fri May 31 12:00:24 2024  0.000000 seconds
```

Power off and reboot; the system time is still in 2030.

```text
root@fl-imx6ull:~# date -R
Fri, 31 May 2030 20:00:35 +0800
```

**Solution:**

Method 1: Delete the timestamp and set the correct time again.

```text
root@fl-imx6ull:~# rm /etc/timestamp
root@fl-imx6ull:~# date -s "20240531 12:00:00"
Fri May 31 12:00:00 UTC 2024
root@fl-imx6ull:~# hwclock -wu
root@fl-imx6ull:~# hwclock -r
Fri May 31 12:00:24 2024  0.000000 seconds
```

Method 2: After setting the correct time, run `reboot` to rewrite the timestamp.

```text
root@fl-imx6ull:~# date -s "20240531 12:00:00"
Fri May 31 12:00:00 UTC 2024
root@fl-imx6ull:~# hwclock -wu
root@fl-imx6ull:~# hwclock -r
Fri May 31 12:00:24 2024  0.000000 seconds
root@fl-imx6ull:~# reboot
......
```

### Attachments

Time zone files:

[zoneinfo.tar](https://forlinx-book.yuque.com/attachments/yuque/0/2024/tar/43558080/1733734915571-ccec6b93-b7a9-4a82-88a1-798240f07c34.tar)
