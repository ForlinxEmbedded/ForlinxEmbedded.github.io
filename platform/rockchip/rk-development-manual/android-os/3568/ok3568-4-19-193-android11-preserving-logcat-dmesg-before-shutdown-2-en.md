# OK3568 4.19.193 Android 11 Preserving Logcat and Dmesg Logs from Before Shutdown (Android System Log Retention)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 21/04/2025 | V1.0 | Initial release |

## Overview

This guide describes how to preserve logcat and dmesg logs from before shutdown.

## 1. Adding the Following Two Nodes to the DTS File

```html
ramoops_mem: ramoops_mem {
    reg = <0x0 0x110000 0x0 0xf0000>;
    reg-names = "ramoops_mem";
};
 
ramoops {
    compatible = "ramoops";
    record-size = <0x0 0x20000>;
    console-size = <0x0 0x80000>;
    ftrace-size = <0x0 0x00000>;
    pmsg-size = <0x0 0x50000>;
    memory-region = <&ramoops_mem>;
};
```

## 2. Viewing the Last Log on the Device

```shell
130|root@rk3399:/sys/fs/pstore # ls
dmesg-ramoops-0   Log saved after the previous kernel panic.
pmsg-ramoops-0    Log from the previous userspace session and Android log.
ftrace-ramoops-0    Print the function trace for a specific time period.
console-ramoops-0  last_log Kernel log from the previous boot; only messages with priority higher than the default log level are retained
log。
```

## 3. How to Use

```shell
cat dmesg-ramoops-0
cat console-ramoops-0
logcat -L （pmsg-ramoops-0） Extract and parse it with logcat
#logcat -L /sys/fs/pstore/pmsg-ramoops-0 > /sdcard/logcat_last_crash.log
#adb pull logcat_last_crash.log ./
cat ftrace-ramoops-0
```
