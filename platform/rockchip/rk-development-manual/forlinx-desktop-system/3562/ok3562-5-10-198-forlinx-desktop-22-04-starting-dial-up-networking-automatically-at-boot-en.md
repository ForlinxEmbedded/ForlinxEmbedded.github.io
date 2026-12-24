# OK3562 5.10.198 Forlinx Desktop 22.04 Starting Dial-Up Networking Automatically at Boot

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 12/09/2025 | V1.0 | Initial release |


## Overview

This document describes how to start dial-up networking automatically at boot on the OK3562 Ubuntu system.

## 1. Introduction

This example shows a boot-time auto-dial service for a 4G module; you can use it as a reference when designing autostart functions for other modules.

## 2. Procedure

1. Create `/home/forlinx/quectel-start.sh` to perform dial-up:

```text
#!/bin/bash
for i in {1..10}; do
    if [ -e /dev/qcqmi0 ]; then break; fi
    sleep 1
done
/usr/bin/quectel-CM &
```text
The loop waits up to 10 seconds for the `/dev/qcqmi0` QMI interface to appear before continuing.

2. Make the script executable:

```text
root@ok3562:/#chmod +777 /home/forlinx/quectel-start.sh
```text
3. Create and edit the service file `/etc/systemd/system/start.service`:

```text
root@ok3562:/# vi /etc/systemd/system/start.service
```text
Contents of `start.service`:

```text
[Unit]
Description=/etc/rc.local Compatibility
After=multi-user.target

[Service]
Type=forking
ExecStart=/home/forlinx/quectel-start.sh

[Install]
WantedBy=multi-user.target
```text
4. Reload systemd and enable the service to start at boot:

```text
root@ok3562:/# systemctl daemon-reload
root@ok3562:/# systemctl enable start.service
root@ok3562:/# systemctl start start.service
```text
5. Save and reboot:

```text
root@ok3562:/# sync
root@ok3562:/# reboot
```text
## 3. Verification

![4G dial-up verification 1](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3562/ok3562-5-10-198-forlinx-desktop-22-04-starting-dial-up-networking-automatically-at-boot-en/1779416153682_c8eaf5f8_1832_496e_9806_45ee70c4200b.png)

![4G dial-up verification 2](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3562/ok3562-5-10-198-forlinx-desktop-22-04-starting-dial-up-networking-automatically-at-boot-en/1779416189155_82fd62c1_f9c3_4ea0_bd4e_9e0378321261.png)
