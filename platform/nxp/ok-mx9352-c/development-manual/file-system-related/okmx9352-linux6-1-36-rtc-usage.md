# OKMX9352 Linux 6.1.36 RTC Usage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Linux 6.1.36 operating system on the Forlinx OKMX93xx series platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/02/2023 | V1.0 | Initial Version |

## Overview

This document describes how to configure the time zone on the OKMX93xx series development board.

> **Note:** Please refer to [Kernel and Device Tree Modification](../kernel-device-tree/okmx9352-linux6-1-36-kernel-and-device-tree-modification.md) to confirm which device tree you are using.

## 1. Time Synchronization via NTP

i.MX93 supports NTP time synchronization. You can obtain the time from an NTP server using the `ntpdate` command. With the board connected to the external network, run the following command:

```plain
root@ok-mx93:~# ntpdate cn.pool.ntp.org                // NTP time synchronization
 8 May 02:15:12 [  146.081931] systemd-journald[183]: Oldest entry in /run/log/journal/eff65e923ca4437f8903c36fd7aa0d79/system.journal is older than the configured file retention duration (1month), suggesting rotation.
ntpdate[782]: ste[  146.100692] systemd-journald[183]: /run/log/journal/eff65e923ca4437f8903c36fd7aa0d79/system.journal: Journal header limits reached or header out-of-date, rotating.
p time server 78.46.102.180 offset +32373024.924745 sec
root@ok-mx93:~# date
Mon May  8 02:15:25 -08 2023
```

## 2. Time Zone Configuration

The time zone files supported by i.MX93 are located in `/usr/share/zoneinfo/`. To change the time zone, replace `/etc/localtime` with the desired time zone file from that directory.

Taking UTC+8 as an example, we use the Shanghai time zone and create a symbolic link from `/usr/share/zoneinfo/Asia/Shanghai` to `/etc/localtime`:

First remove `/etc/localtime`, then create the symbolic link:

```plain
root@ok-mx93:~# rm /etc/localtime                                       // Remove the original time zone file
root@ok-mx93:~# ln -s /usr/share/zoneinfo/Asia/Shanghai /etc/localtime  // Create the symbolic link
root@ok-mx93:~# date -R                                                // Check the time zone
Tue, 03 May 2022 02:27:36 +0800
```

## 3. Modifying the Time Zone in the Root File System Image

When flashing boards in bulk, replacing the time zone file on each board individually is impractical. In this case, modify the root file system archive directly, repackage it after changing the time zone file, replace the archive in the flashing tool, and use the updated flashing tool for subsequent programming.

The i.MX93 root file system in the source code is located at `OKMX93-linux-sdk/OKMX93-linux-fs/rootfs`.

Run the following commands in the Ubuntu development environment:

```plain
$ cd ok-mx93/OKMX93-linux-sdk/
$ rm OKMX93-linux-fs/rootfs/etc/localtime
$ ln -s OKMX93-linux-fs/rootfs/usr/share/zoneinfo/Asia/Shanghai /etc/localtime
$ . environment-setup-aarch64-toolchain    // Set up environment variables
$ ./build.sh mkfs                         // Repackage the root file system
```
