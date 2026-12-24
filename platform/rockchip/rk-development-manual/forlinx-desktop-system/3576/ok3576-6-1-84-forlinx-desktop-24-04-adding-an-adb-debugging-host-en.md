# OK3576 6.1.84 Forlinx Desktop 24.04 Adding an ADB Debugging Host

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 03/08/2026 | V1.0 | Initial release |


## Overview

Enable ADB host support on Ubuntu so the board can connect to other ADB devices.

## 1. Background

OK3576 Ubuntu 24.04 does not support acting as an ADB host to connect to other ADB devices by default.

## 2. Procedure

Download the attachment, then copy it to the development board via a USB drive or `scp`.

Extract the archive to the target directory:

```text
unzip platform-tools-latest-linux.zip -d /opt
```text
Edit `/root/.bashrc` and add the following line at the end (make sure the path matches your extraction directory):

```text
export PATH=$PATH:/opt/platform-tools
```text
Save and exit, then apply the change immediately:

```text
source /root/.bashrc
```text
## 3. Verification

```text
adb --version
```text
Connect to another ADB-capable device:

![Connecting to a remote ADB device](https://cdn.nlark.com/yuque/0/2026/png/43555823/1785728305833-dee73692-3581-468a-ac76-06cdcf6c950d.png)

## 4. Note

Because the OK3576 has a full-featured Type-C port, connecting a device to the Type-C port is generally required; the Type-A ports default to host mode. For Type-C to Type-C connections, the data role depends on negotiation, since both ends are dual-role devices and may randomly negotiate as host or device. The board can force host mode with:

```text
cat /sys/class/typec/port0/data_role
echo host > /sys/class/typec/port0/data_role  /* Switch to host */
```text
![Type-C data role setting](https://cdn.nlark.com/yuque/0/2026/png/43555823/1785805476838-9860d4b4-82ce-41eb-a4d4-7013bb37aa6f.png)

## 5. Attachment

[platform-tools-latest-linux.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/43555823/1785728325176-a60f06f2-b84b-449a-a9fc-2fcbd7723963.zip)
