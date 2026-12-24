# OK3568 4.19.206 Forlinx Desktop 20.04 EM05-CE Auto Dial-Up via rc-local.service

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

Add the `rc-local.service` service to dial up automatically at boot.

**Note:** Some customers reported that this method has a small probability of service conflict preventing `rc-local.service` from starting, so automatic dial-up fails. If that happens, use the alternative method: [OK3568 4.19.206 Forlinx Desktop 20.04 EM05-CE Auto Dial-Up via start.service](https://forlinx-book.yuque.com/rh74yu/rkword/ixe5n43nfafztc70)

## 1. Introduction

Add the `rc-local.service` service to dial up automatically at boot.

Prerequisites: connect the 4G module and insert the SIM card before powering on the development board.

**When testing, pay attention to the SIM card insertion direction (silkscreen marking on the carrier board), connect the antenna, and use a standard SIM card.**

![](https://cdn.nlark.com/yuque/0/2024/png/48486201/1729754962298-bfa3fd66-80ec-487e-abf2-632a98c43c61.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_33%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp%2Fresize%2Cw_937%2Climit_0)

![](https://cdn.nlark.com/yuque/0/2024/png/48486201/1729754991601-4e2f64dd-7238-48e5-9259-09fd794b4a4d.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_35%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp%2Fresize%2Cw_937%2Climit_0)

System information:

```text
root@ok3568:~# cat /etc/issue
Ubuntu 20.04.4 LTS \n \l
root@ok3568:~#
```text
## 2.1 Testing the 4G Module

Check whether the 4G module is detected:

```text
lsusb    # Check the 4G module
Bus 006 Device 001: ID 1d6b:0003 Linux Foundation 3.0 root hub
Bus 005 Device 002: ID 2c7c:0125 Quectel Wireless Solutions Co., Ltd. EC25 LTE modem
Bus 005 Device 001: ID 1d6b:0002 Linux Foundation 2.0 root hub
Bus 004 Device 001: ID 1d6b:0001 Linux Foundation 1.1 root hub
Bus 002 Device 001: ID 1d6b:0002 Linux Foundation 2.0 root hub
Bus 003 Device 001: ID 1d6b:0001 Linux Foundation 1.1 root hub
Bus 001 Device 001: ID 1d6b:0002 Linux Foundation 2.0 root hub
```text
Run a dial-up test:

```text
quectel-CM & # Dial-up test
root@ok3568:~# quectel-CM &
[1] 1305
root@ok3568:~# [10-24_17:07:31:015] QConnectManager_Linux_V1.6.4
[10-24_17:07:31:016] Find /sys/bus/usb/devices/5-1 idVendor=0x2c7c idProduct=0x125, bus=0x005, dev=0x002
[10-24_17:07:31:024] Auto find qmichannel = /dev/qcqmi0
[10-24_17:07:31:029] Auto find usbnet_adapter = usb0
[10-24_17:07:31:033] netcard driver = GobiNet, driver version = 22-Aug-2005
[10-24_17:07:31:041] Modem works in QMI mode
[10-24_17:07:31:096] Get clientWDS = 7
[10-24_17:07:31:128] Get clientDMS = 8
[10-24_17:07:31:161] Get clientNAS = 9
[10-24_17:07:31:192] Get clientUIM = 10
[10-24_17:07:31:224] Get clientWDA = 11
[10-24_17:07:31:256] requestBaseBandVersion EM05CEFCR06A04M1G_ND
[10-24_17:07:31:384] requestGetSIMStatus SIMStatus: SIM_READY
[10-24_17:07:31:416] requestGetProfile[1] cmnet///0/IPV4V6
[10-24_17:07:31:448] requestRegistrationState2 MCC: 460, MNC: 0, PS: Attached, DataCap: LTE
[10-24_17:07:31:480] requestQueryDataCall IPv4ConnectionStatus: DISCONNECTED
[10-24_17:07:31:482] ifconfig usb0 0.0.0.0
[10-24_17:07:31:506] ifconfig usb0 down
[10-24_17:07:31:992] requestSetupDataCall WdsConnectionIPv4Handle: 0x86dc87e0
[10-24_17:07:32:152] ifconfig usb0 up
[10-24_17:07:32:173] dhclient -4 -d --no-pid usb0
Internet Systems Consortium DHCP Client 4.4.1
Copyright 2004-2018 Internet Systems Consortium.
All rights reserved.
For info, please visit https://www.isc.org/software/dhcp/

Listening on LPF/usb0/be:fe:bf:51:53:8b
Sending on   LPF/usb0/be:fe:bf:51:53:8b
Sending on   Socket/fallback
DHCPREQUEST for 10.254.3.172 on usb0 to 255.255.255.255 port 67 (xid=0x2312023a)
DHCPNAK from 10.30.141.45 (xid=0x3a021223)
DHCPDISCOVER on usb0 to 255.255.255.255 port 67 interval 3 (xid=0x4ffe3826)
DHCPOFFER of 10.30.141.44 from 10.30.141.45
DHCPREQUEST for 10.30.141.44 on usb0 to 255.255.255.255 port 67 (xid=0x2638fe4f)
DHCPACK of 10.30.141.44 from 10.30.141.45 (xid=0x4ffe3826)
bound to 10.30.141.44 -- renewal in 3534 seconds.
```text
Network test:

```text
PING www.a.shifen.com (39.156.66.18) 56(84) bytes of data.
64 bytes from 39.156.66.18: icmp_seq=1 ttl=50 time=97.9 ms
64 bytes from 39.156.66.18: icmp_seq=2 ttl=50 time=83.1 ms
64 bytes from 39.156.66.18: icmp_seq=3 ttl=50 time=213 ms
64 bytes from 39.156.66.18: icmp_seq=4 ttl=50 time=54.6 ms
64 bytes from 39.156.66.18: icmp_seq=5 ttl=50 time=96.3 ms
64 bytes from 39.156.66.18: icmp_seq=6 ttl=50 time=104 ms
64 bytes from 39.156.66.18: icmp_seq=7 ttl=50 time=94.5 ms
^C
--- www.a.shifen.com ping statistics ---
7 packets transmitted, 7 received, 0% packet loss, time 6011ms
rtt min/avg/max/mdev = 54.630/106.229/212.937/46.126 ms
root@ok3568:~#
```text
## 2.2 Enabling Auto Dial-Up at Boot

Check `/etc/rc.local`; the corresponding service is not present by default. Add `rc-local.service`:

```text
sudo vim /etc/systemd/system/rc-local.service
```text
Add the following content:

```text
[Unit]
Description=/etc/rc.local Compatibility
ConditionPathExists=/etc/rc.local
After=multi-user.target

[Service]
Type=forking
ExecStart=/etc/rc.local start
TimeoutSec=0
StandardOutput=tty
RemainAfterExit=yes
SysVStartPriority=99

[Install]
WantedBy=multi-user.target
```text
Enable the service:

```text
sudo systemctl enable rc-local.service
```text
Create `/etc/rc.local`:

```text
#!/bin/sh -e
##
## rc.local
#
# This script is executed at the end of each multiuser runlevel.
# Make sure that the script will "exit 0" on success or any other
# value on error.
#
# In order to enable or disable this script just change the execution
# bits.
#
# By default this script does nothing.

exit 0
```text
Create the 4G auto dial-up script `/etc/init.d/S994g_loader.sh`:

```text
#!/bin/sh -e
### BEGIN INIT INFO
# Provides:          EM05_CE_startup_script
# Required-Start:    mountkernfs $local_fs urandom
# Required-Stop:     $local_fs
# Default-Start:     S
# Default-Stop:      0 6
# Short-Description: EM05_CE_startup_script
# Description:       quectelCM_startup
### END INIT INFO

echo "EM05-CE Start"
quectel-CM &
```text
Execute the script from `/etc/rc.local`:

```text
#!/bin/sh -e
##
## rc.local
#
# This script is executed at the end of each multiuser runlevel.
# Make sure that the script will "exit 0" on success or any other
# value on error.
#
# In order to enable or disable this script just change the execution
# bits.
#
# By default this script does nothing.

#echo "4g_start"
/etc/init.d/S994g_loader.sh start
exit 0
```text
Run `sync` and reboot to test:

![](https://cdn.nlark.com/yuque/0/2024/png/48486201/1729761816740-5c22591f-0245-4e54-80c6-a370ea631c8a.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_42%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp%2Fresize%2Cw_937%2Climit_0)

Network test after reboot:

![](https://cdn.nlark.com/yuque/0/2024/png/48486201/1729761864463-308d9d74-f2b1-43f6-b506-1273e8349865.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_34%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp)
