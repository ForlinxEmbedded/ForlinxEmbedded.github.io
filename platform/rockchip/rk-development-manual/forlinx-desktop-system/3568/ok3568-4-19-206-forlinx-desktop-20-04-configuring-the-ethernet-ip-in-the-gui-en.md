# OK3568 4.19.206 Forlinx Desktop 20.04 Configuring the Ethernet IP in the GUI

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 09/06/2026 | V1.0 | Initial release |


## Overview

Verified on the R4 image.

## 1. Background

Ubuntu 20.04 does not support changing the Ethernet IP address in the GUI.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-configuring-the-ethernet-ip-in-the-gui-en/1780966677465_d39ba329_5c3a_4b90_b680_f75c8e1c6298.png)

In the network connection settings, the buttons for `ethX` are greyed out and cannot be selected, and **Edit Connections** is empty with no editable entries.

## 2. Reason

By default, the Ethernet IP address is changed from the serial console by editing the network configuration file:

```text
root@ok3568:~# vi /etc/netplan/01-netcfg.yaml
network:
        ethernets:
                eth0:
                        addresses: [192.168.0.123/24]
                        gateway4: 192.168.0.1
                        nameservers:
                                addresses: [114.114.114.114,8.8.8.8]
                eth1:
                        dhcp4: true
        version: 2
```text
The default `01-netcfg.yaml` does not declare `renderer: NetworkManager`. In this case, Netplan passes the configuration to `systemd-networkd` as the backend, and the YAML fixes the static IP and DHCP settings.

With this configuration, even when NetworkManager detects `eth0` and `eth1`, both interfaces are already managed by `systemd-networkd`, so NetworkManager marks them as **Unmanaged**:

```text
root@ok3568:~# nmcli device status
```text
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-configuring-the-ethernet-ip-in-the-gui-en/1780966749915_62fb40c0_17f5_4023_b90c_49e84e9ebeb6.png)

Check `systemd-networkd`:

```text
root@ok3568:~# networkctl list
# Use the following for more detailed information
root@ok3568:~# networkctl status eth0
root@ok3568:~# networkctl status eth1
```text
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-configuring-the-ethernet-ip-in-the-gui-en/1780966767317_3b2318ec_6df8_44fb_9eab_5190455fe602.png)

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-configuring-the-ethernet-ip-in-the-gui-en/1780966776907_119ce3c6_3c4d_49ec_947e_35d616b853b4.png)

This confirms that the Ethernet devices are completely taken over by `systemd-networkd`. To modify the IP address in the GUI, `NetworkManager` must take over both network interfaces.

The system has `network-manager-gnome` installed by default, which is the official NetworkManager graphical front end used by Ubuntu's network settings. Its two key components for configuring Ethernet IPs in the GUI are `nm-connection-editor` (the standalone configuration window) and `nm-applet` (the tray icon in the lower-right corner of the desktop).

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-configuring-the-ethernet-ip-in-the-gui-en/1780966808005_48603089_aa40_4f30_8e28_c256059ed10b.png)

## 3. Implementation

Modify the default network configuration file to hand network configuration over to NetworkManager:

```text
root@ok3568:/etc/netplan# cat 01-netcfg.yaml
network:
        version: 2
        renderer: NetworkManager
```text
Replace the original file content with the three lines above, then run:

```text
root@ok3568:~# netplan generate
root@ok3568:~# netplan apply
root@ok3568:~# systemctl restart NetworkManager
```text
It is recommended to reboot afterwards. Then open the tray icon and choose **Edit Connections** at the bottom (if most options are greyed out, the Ethernet cable is not plugged in; connect the cable first).

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-configuring-the-ethernet-ip-in-the-gui-en/1780966834799_8e5daecf_f1e4_4d58_96b0_b9b12d0dcc95.png)

Two devices appear. Select one and click the gear icon in the lower-left corner to open the IPv4 settings:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-configuring-the-ethernet-ip-in-the-gui-en/1780966853770_18b7485a_67bc_4f2a_9368_9368dfdd30ad.png)

After entering the configuration, click **Save** in the lower-right corner:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-configuring-the-ethernet-ip-in-the-gui-en/1780966865862_5505cbed_ef6a_435c_b613_a4bdcfb528ec.png)

The system connects automatically. You can then verify the network from a terminal:

```text
root@ok3568:~# ifconfig
eth0: flags=4163<UP,BROADCAST,RUNNING,MULTICAST>  mtu 1500
        inet 172.20.2.151  netmask 255.255.255.0  broadcast 172.20.2.255
        inet6 fe80::eef3:e589:1089:f24a  prefixlen 64  scopeid 0x20<link>
        ether ee:b6:af:91:87:71  txqueuelen 1000  (Ethernet)
        RX packets 6144  bytes 908891 (908.8 KB)
        RX errors 0  dropped 0  overruns 0  frame 0
        TX packets 524  bytes 86775 (86.7 KB)
        TX errors 0  dropped 0 overruns 0  carrier 0  collisions 0
        device interrupt 39

eth1: flags=4099<UP,BROADCAST,MULTICAST>  mtu 1500
        ether 1a:b4:e3:9c:e5:ed  txqueuelen 1000  (Ethernet)
        RX packets 0  bytes 0 (0.0 B)
        RX errors 0  dropped 0  overruns 0  frame 0
        TX packets 0  bytes 0 (0.0 B)
        TX errors 0  dropped 0 overruns 0  carrier 0  collisions 0
        device interrupt 41

lo: flags=73<UP,LOOPBACK,RUNNING>  mtu 65536
        inet 127.0.0.1  netmask 255.0.0.0
        inet6 ::1  prefixlen 128  scopeid 0x10<host>
        loop  txqueuelen 1000  (Local Loopback)
        RX packets 1172  bytes 85492 (85.4 KB)
        RX errors 0  dropped 0  overruns 0  frame 0
        TX packets 1172  bytes 85492 (85.4 KB)
        TX errors 0  dropped 0  overruns 0  carrier 0  collisions 0

root@ok3568:~# ping www.baidu.com -I eth0 -c 10
PING www.a.shifen.com (183.2.172.177) from 172.20.2.151 eth0: 56(84) bytes of data.
64 bytes from 183.2.172.177: icmp_seq=1 ttl=52 time=41.4 ms
64 bytes from 183.2.172.177: icmp_seq=2 ttl=52 time=40.9 ms
64 bytes from 183.2.172.177: icmp_seq=3 ttl=52 time=39.9 ms
64 bytes from 183.2.172.177: icmp_seq=4 ttl=52 time=43.8 ms
64 bytes from 183.2.172.177: icmp_seq=5 ttl=52 time=39.9 ms
64 bytes from 183.2.172.177: icmp_seq=6 ttl=52 time=40.5 ms
64 bytes from 183.2.172.177: icmp_seq=7 ttl=52 time=40.8 ms
64 bytes from 183.2.172.177: icmp_seq=8 ttl=52 time=40.8 ms
64 bytes from 183.2.172.177: icmp_seq=9 ttl=52 time=40.5 ms
64 bytes from 183.2.172.177: icmp_seq=10 ttl=52 time=62.7 ms

--- www.a.shifen.com ping statistics ---
10 packets transmitted, 10 received, 0% packet loss, time 9015ms
rtt min/avg/max/mdev = 39.853/43.122/62.709/6.613 ms
root@ok3568:~#
```text
