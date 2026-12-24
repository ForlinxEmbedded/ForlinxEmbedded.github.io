# OK3568 4.19.206 Forlinx Desktop 20.04 Disabling the Bluetooth Service

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/01/2025 | V1.0 | Initial release |


## Overview

Disable the Bluetooth service on OK3568-C Forlinx Desktop 20.04 (User Documentation R3).

## 1. Introduction

Disable the Bluetooth service in Forlinx Desktop with the Ubuntu 20.04 file system.

## 2. Procedure

### 2.1 Locate the Bluetooth Service

```text
root@ok3568:~# systemctl list-units | grep Bluetooth
```text
![Bluetooth unit list](https://cdn.nlark.com/yuque/0/2025/png/45534390/1737686934592-1deeecb0-042a-4672-84b1-563ae18d30a6.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_36%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp)

Check the Bluetooth service status:

```text
root@ok3568:~# systemctl status bluetooth.service
```text
![Bluetooth service running](https://cdn.nlark.com/yuque/0/2025/png/45534390/1737687079869-9acf30f1-0b11-4060-a562-8b174b3638c9.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_23%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp)

The Bluetooth service is currently enabled and running.

### 2.2 Disable the Bluetooth Service

Prevent the Bluetooth service from starting at boot:

```text
root@ok3568:~# sudo systemctl disable bluetooth.service
```text
Save and reboot:

```text
root@ok3568:~# sync
root@ok3568:~# reboot
```text
Check the status again:

```text
root@ok3568:~# systemctl status bluetooth.service
```text
![Bluetooth service stopped](https://cdn.nlark.com/yuque/0/2025/png/45534390/1737687439264-29f995a7-73b3-4a22-92aa-b68a2e676a20.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_38%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp)

The Bluetooth service is no longer running.

### 2.3 Prevent the Bluetooth Module from Loading

To prevent the Bluetooth driver modules from loading at boot, add the following lines at the end of `/etc/modprobe.d/blacklist.conf`:

```text
blacklist bluetooth
blacklist btusb
```text
Run `sync` and reboot for the change to take effect.
