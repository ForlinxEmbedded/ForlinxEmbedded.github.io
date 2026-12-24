# OK3568 4.19.206 Forlinx Desktop 20.04 Enabling Wi-Fi AP Mode from the Command Line

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/02/2022 | V1.0 | Initial release |


## Overview

This manual enables Wi-Fi AP hotspot mode on the Ubuntu file system so that a mobile phone can connect to the OK3568 hotspot to access the internet.

**Note:** Verified only on the Forlinx Desktop R3 materials.

## 1. Procedure

**Note: All operations below are performed as the `forlinx` user.**

First make sure the board can access the internet normally, then run `sudo apt update` and install the required packages:

```text
forlinx@ok3568:~$ sudo apt update
```text
```text
forlinx@ok3568:~$ sudo apt-get install isc-dhcp-server hostapd rfkill
```text
Copy `wifi.zip` from the attachment to any directory on the OK3568 development board and extract it:

```text
forlinx@ok3568:~$ sudo unzip wifi.zip
```text
Copy `dhcpd.conf` to `/etc/dhcp/`, `hostapd.conf` to `/etc/`, and `wifi.sh` to `/usr/bin/`:

```text
forlinx@ok3568:~$ sudo cp dhcpd.conf /etc/dhcp/
```text
```text
forlinx@ok3568:~$ sudo cp hostapd.conf /etc/
```text
```text
forlinx@ok3568:~$ sudo cp wifi.sh /usr/bin/
```text
Grant execute permission:

```text
forlinx@ok3568:~$ sudo chmod 777 /usr/bin/wifi.sh
```text
Then turn off Wi-Fi in the GUI, run `sync`, and reboot the development board:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-enabling-wi-fi-ap-mode-from-the-command-line-en/1735608678473_3d42c626_999f_40cd_a4a1_2e93d83bec73.png)

After reboot, run `sudo wifi.sh`:

```text
forlinx@ok3568:~$ sudo wifi.sh
Copyright 2004-2018 Internet Systems Consortium.
All rights reserved.Using interface mlan0 with hwaddr e8:fb:1c:67:39:db and ssid "forlinx"

For info, please visit https://www.isc.org/software/dhcp/
Config file: /etc/dhcp/dhcpd.conf
Database file: /var/lib/dhcp/dhcpd.leases
PID file: /var/run/dhcpd.pid
Wrote 6 leases to leases file.
mlan0: interface state UNINITIALIZED->ENABLED
mlan0: AP-ENABLED
Listening on LPF/mlan0/e8:fb:1c:67:39:db/192.168.0.0/24
Sending on   LPF/mlan0/e8:fb:1c:67:39:db/192.168.0.0/24
Sending on   Socket/fallback/fallback-net
Server starting service.

mlan0: STA ec:56:23:1a:f8:fd IEEE 802.11: associated
mlan0: AP-STA-CONNECTED ec:56:23:1a:f8:fd
mlan0: STA ec:56:23:1a:f8:fd RADIUS: starting accounting session AD216BCFAA2A6C25
mlan0: STA ec:56:23:1a:f8:fd WPA: pairwise key handshake completed (RSN)
DHCPDISCOVER from ec:56:23:1a:f8:fd via mlan0
DHCPOFFER on 192.168.0.29 to ec:56:23:1a:f8:fd (nova_5i-2b3a69fcbb) via mlan0
DHCPREQUEST for 192.168.0.29 (192.168.0.1) from ec:56:23:1a:f8:fd (nova_5i-2b3a69fcbb) via mlan0
DHCPACK on 192.168.0.29 to ec:56:23:1a:f8:fd (nova_5i-2b3a69fcbb) via mlan0
```text
The phone can now find the Wi-Fi network named `forlinx`; the default password is `12345678`.

`hostapd.conf` configures the wireless network information (SSID and password), and `dhcpd.conf` configures dynamic IP assignment for the Wi-Fi AP.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-enabling-wi-fi-ap-mode-from-the-command-line-en/1735611017441_754d07b6_dca7_47ac_af37_6038fca1504d.png)

If the phone connects to the hotspot but still cannot access the internet, configure network forwarding as follows.

**Note:** Make sure the interface being forwarded can reach the internet. Here, `eth0` is used; configure `eth0` and verify internet access first.

```text
forlinx@ok3568:~$ su
Password: root (not displayed)
root@ok3568:/home/forlinx# echo 1 > /proc/sys/net/ipv4/ip_forward     # Enable IP forwarding
root@ok3568:/home/forlinx# iptables -t nat -A POSTROUTING -s 192.168.0.0/24 -o eth0 -j MASQUERADE   # Forward 192.168.0.x through eth0
root@ok3568:/home/forlinx# iptables -A FORWARD -i mlan0 -j ACCEPT     # Allow forwarding from mlan0
root@ok3568:/home/forlinx# ifconfig
eth0: flags=4163<UP,BROADCAST,RUNNING,MULTICAST>  mtu 1500
        inet 172.20.2.114  netmask 255.255.255.0  broadcast 172.20.2.255
        inet6 fe80::6458:3cff:fef3:192c  prefixlen 64  scopeid 0x20<link>
        ether 66:58:3c:f3:19:2c  txqueuelen 1000  (Ethernet)
        RX packets 97892  bytes 49598608 (49.5 MB)
        RX errors 0  dropped 3298  overruns 0  frame 0
        TX packets 62445  bytes 7521628 (7.5 MB)
        TX errors 0  dropped 0 overruns 0  carrier 0  collisions 0
        device interrupt 39
mlan0: flags=4163<UP,BROADCAST,RUNNING,MULTICAST>  mtu 1500
        inet 192.168.0.1  netmask 255.255.255.0  broadcast 192.168.0.255
        ether e8:fb:1c:67:39:db  txqueuelen 1000  (Ethernet)
        RX packets 31106  bytes 4044941 (4.0 MB)
        RX errors 0  dropped 0  overruns 0  frame 0
        TX packets 37357  bytes 33180410 (33.1 MB)
        TX errors 7  dropped 0 overruns 0  carrier 0  collisions 0
```text
## 2. Test Result

Internet access works normally.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-enabling-wi-fi-ap-mode-from-the-command-line-en/1735611089198_8d0703eb_2b5a_4ee0_adc1_bf882311f905.png)

## 3. Attachment

[wifi.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2024/zip/45534390/1735538924194-da62d211-2473-4800-979d-ab11fca41470.zip)
