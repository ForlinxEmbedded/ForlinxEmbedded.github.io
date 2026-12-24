# OK3568 4.19.206 Forlinx Desktop 20.04 EM05-CE Auto Dial-Up via start.service

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 23/12/2024 | V1.0 | Initial release |


## Overview

Enable automatic 4G module dial-up at boot using a systemd service.

## 1. Introduction

This example shows an auto-dial service for a 4G module; you can use it as a reference when designing boot autostart functions for other modules.

## 2. Procedure

### 2.1 Create the 4G Start Script

```text
root@ok3568:~# cd /home/forlinx/
root@ok3568:/home/forlinx# vi 4g_start.sh
```text
Add the following content:

```text
#!/bin/bash
echo "4G_start"
quectel-CM &
```text
### 2.2 Make the Script Executable

```text
root@ok3568:/home/forlinx# chmod 777 4g_start.sh
```text
### 2.3 Create the Service File

Create and edit `/etc/systemd/system/start.service`:

```text
root@ok3568:/# vi /etc/systemd/system/start.service
```text
Add the following content:

```text
[Unit]
Description=/etc/rc.local Compatibility
After=multi-user.target

[Service]
Type=forking
ExecStart=/home/forlinx/4g_start.sh

[Install]
WantedBy=multi-user.target
```text
### 2.4 Enable the Service

```text
root@ok3568:/# systemctl daemon-reload
root@ok3568:/# systemctl enable start.service
root@ok3568:/# systemctl start start.service
```text
### 2.5 Save and Reboot

```text
root@ok3568:/# sync
root@ok3568:/# reboot
```text
## 3. Verification

![4G dial-up verification 1](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-em05-ce-auto-dial-up-via-start-service-en/1734945826870_6a7522e0_0b6c_424b_b694_656bb8786f43.webp)

![4G dial-up verification 2](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-em05-ce-auto-dial-up-via-start-service-en/1734945874981_360bf543_0d88_4863_892f_6fd449b79c54.webp)
