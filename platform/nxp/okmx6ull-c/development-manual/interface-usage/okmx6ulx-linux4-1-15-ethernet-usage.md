# OKMX6ULx Linux 4.1.15 Ethernet Usage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Linux 4.1.15 operating system on the Forlinx OKMX6ULx series platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/02/2022 | V1.0 | Initial Version |

## Overview

This document describes how to use Ethernet on the OKMX6ULx series development board. Users can follow this document to perform the operations.

## 1. Configuring Network Interfaces

### 1.1 Temporarily Setting Network Interface Parameters

Set a static IP address

```text
root@fl-imx6ull:~# ifconfig eth0 192.168.0.232
```

Set the netmask

```text
root@fl-imx6ull:~# ifconfig eth0 netmask 255.255.255.0
```

Set the gateway

```text
root@fl-imx6ull:~# route add default gw 192.168.0.1
```

Set DNS

```text
root@fl-imx6ull:~# echo "nameserver 8.8.8.8" > /etc/resolv.conf
```

### 1.2 Modifying Configuration Files

#### 1.2.1 Modifying the IP Address / Gateway

```text
# Wired or wireless interfaces

auto eth0
#iface eth0 inet dhcp
iface eth0 inet static
address 192.168.0.232
netmask 255.255.255.0
gateway 192.168.0.1
broadcast 192.168.0.255

auto eth1
iface eth1 inet dhcp
```

#### 1.2.2 Removing IP / Gateway Settings from Auto-Start Scripts

> /etc/rc.local
>
> /etc/autorun.sh
>

Remove the IP / gateway settings from it, for example, delete the following:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-ethernet-usage/1723191326546_c610faac_8d15_4020_976a_c1c0ffac364f.png)

#### 1.2.3 Setting DNS

```text
root@fl-imx6ull:~# echo"nameserver 8.8.8.8" > /etc/resolv.conf
```

## 4. Removing the connmand Service

```text
root@fl-imx6ull:~# rm /user/sbin/connmand
root@fl-imx6ull:~# sync
```

## 2. Implementing Network Forwarding

### 2.1 Test Platform

OKMX6ULL development board;

OKMX9352 development board;

### 2.2 Hardware Connection

### 2.3 Subnet Configuration

### 2.4 IP Configuration

> eth0：172.16.0.175
>

> eth1：192.168.1.232
>

OKMX9352 development board:

> eth0：192.168.1.20
>

Set the IP address and gateway on each board with the following commands

OKMX6ULL development board:

```text
root@fl-imx6ull:~# ifconfig eth0 172.16.0.175
root@fl-imx6ull:~# route add default gw 172.16.0.218
root@fl-imx6ull:~# ping 172.16.0.190
PING 172.16.0.190 (172.16.0.190) 56(84) bytes of data.
64 bytes from 172.16.0.190: icmp_seq=1 ttl=128 time=1.46 ms
64 bytes from 172.16.0.190: icmp_seq=2 ttl=128 time=0.780 ms
root@fl-imx6ull:~# ifconfig eth1 192.168.1.232
```

OKMX9352 development board:

```text
root@ok-mx93:~# ifconfig eth0 192.168.1.200
root@ok-mx93:~# route add default gw 192.168.1.232
root@ok-mx93:~# ping 192.168.1.232
PING 192.168.1.232 (192.168.1.232) 56(84) bytes of data.
64 bytes from 192.168.1.232: icmp_seq=1 ttl=64 time=1.10 ms
```

### 2.5 IP Forwarding Configuration

Enable IP forwarding

```text
root@fl-imx6ull:~# echo 1 > /proc/sys/net/ipv4/ip_forward
```

Set forwarding rules

```text
root@fl-imx6ull:~# iptables -t nat -A POSTROUTING -s 192.168.1.0/24 -o eth0 -j MASQUERADE
root@fl-imx6ull:~# iptables -A FORWARD -i eth1 -j ACCEPT
```

At this point, the OKMX9352 development board can ping devices on the `172` subnet.

```text
root@ok-mx93:~# ping 172.16.0.190
PING 172.16.0.190 (172.16.0.190) 56(84) bytes of data.
64 bytes from 172.16.0.190: icmp_seq=1 ttl=127 time=1.09 ms
64 bytes from 172.16.0.190: icmp_seq=2 ttl=127 time=1.09 ms
```

## 3. Ethernet / WiFi / 4G Priority Configuration

If you want a specific link to take priority for Internet access, modify the routing rules. The modified rules ensure that a specified interface can reach the external network. However, a lower-priority link may fail to return packets when pinging a domain name, because reverse path filtering is enabled by default: it checks whether the reverse path of each incoming packet is the best path, and drops the packet if not.

You can modify `/etc/sysctl.conf` and change `1` to `0` for these two fields to disable source address validation.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-ethernet-usage/1722042157276_d52e0368_6c54_4897_bf11_1ab3c03a9469.png)

This is the default routing table when multiple networks are connected to the board:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-ethernet-usage/1722042157502_bb3b81c8_bf0b_4fa9_bd9c_3aa379daef2d.png)

As shown, routes for Ethernet, 4G, and WiFi are generated automatically. When accessing the Internet, the system selects the faster gateway based on routing cache information and link speed. Linux supports setting priorities for default gateways using the `metric` parameter (hop count): when multiple default gateways exist, packets are transmitted through the interface with the lower metric.

Currently `eth0` has the lowest metric and is listed first, so `eth0` has the highest priority and packets go through `eth0` by default.

If you want packets to go through 4G first, adjust the priority:

Delete the highest-priority `eth0`

```text
route del default gw 172.16.0.1 dev eth0
```

Lower the priority

```text
route add default gw 172.16.0.1 dev eth0 metric 11
```

Check the routing table again: `eth2` (the 4G node) has a metric of 0/10, lower than `eth0`, so packets go through 4G first.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-ethernet-usage/1722042157818_2fa7e440_837a_42cb_ba23_d718c236f2b3.png)

If you want packets to go through `wlan0` first, follow the same approach.

As shown above, `wlan0` is not yet a default gateway. First set `wlan0` as a default gateway:

```text
route add default gw 192.168.4.1 dev wlan0
```

Delete the highest-priority `eth2`

```text
route del default gw 10.110.19.65 dev eth2 metric 0
```

Check the routing table now: since `eth0` was adjusted earlier and `eth2` keeps metric 10, `wlan0` has the highest priority and packets go through `wlan0` first.

** **

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-ethernet-usage/1722042158030_9fc3ebe1_6027_4d1a_98f2_9e99ece2bf1f.png)

****

## 4. Network Interface Bridging

### 4.1 Loading Bridge Support in the Kernel (Common to Linux 3.14.38 and 4.1.15; OKMX6ULL 4.1.15 Used Here)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-ethernet-usage/1724823811529_970de761_408c_46b5_a084_47f83df4777d.webp)

```text
make menuconfig
```

The loading path is:

-->General setup

       -->Networking support

             -->Networking options

                   -->【*】802.1d Ethernet Bridging

Press Space to load, Enter to enter; `[*]` means built into the kernel, `[M]` means built as a module.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-ethernet-usage/1724828149195_9ca1478a_58d1_4f9e_8ee4_3fd4fbc5a7a7.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-ethernet-usage/1724823812337_3a60899f_2d2b_4578_8a91_b1f6b9c1b142.webp)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-ethernet-usage/1724823812614_afd1b1ef_efbc_4e6d_8a4e_619ccc7188aa.webp)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-ethernet-usage/1724823812869_3f8f18be_4179_459f_a737_f5552f608e9b.webp)

Save and exit after modification.
Set the environment variables and compile the kernel.

```text
. /opt/fsl-imx-x11/4.1.15-2.0.0/environment-setup-cortexa7hf-neon-poky-linux-gnueabi
make zImage
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-ethernet-usage/1724823813062_65f08943_353e_4edc_bd01_874c437b7748.webp)

Replace `linux-4.1.15/arch/arm/boot/zImage` on the development board. Refer to the "Flashing the System" chapter of the User Manual for updating the kernel alone.

### 4.2 Configuring BusyBox to Load the brctl Tool

1. Check on the board terminal whether BusyBox includes `brctl`

```text
root@fl-imx6ul:~# busybox
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-ethernet-usage/1724823813269_178fe893_aa2a_4ef2_91b0_4fd5c7da4677.webp)

The highlighted tools are already loaded.

If `brctl` is already loaded, go directly to Section 4.3; otherwise, reconfigure BusyBox to include `brctl`.

2. Configure BusyBox to load `brctl`

Extract the BusyBox source package in the development environment and run `make menuconfig` to configure BusyBox options in the graphical interface.

```text
tar xvf busybox-1.24.1.tar.bz2
cd busybox-1.24.1
make menuconfig
```

a. Check the "Don't use /usr" option

--->Busybox Settings

         --->General Configuration

                ---> [*] Don't use /usr
(This installs BusyBox into the specified directory (default `./_install`). This option must be selected; otherwise `make install` installs BusyBox into `/usr` of the host system and overwrites existing commands. With this option selected, `make install` creates an `_install` directory under the BusyBox directory containing `busybox` and links to it.)

b. Add the cross-compilation path
---> BusyBox Settings

        ---> Build Options
(/opt/fsl-imx-x11/4.1.15-2.0.0/sysroots/x86_64-pokysdk-linux/usr/bin/arm-poky-linux-gnueabi/arm-poky-linux-gnueabi-) Cross Compiler prefix
(/opt/fsl-imx-x11/4.1.15-2.0.0/sysroots/cortexa7hf-neon-poky-linux-gnueabi) Path to sysroot
(-mfloat-abi=hard) Additional CFLAGS
() Additional LDFLAGS
(-L/opt/fsl-imx-x11/4.1.15-2.0.0/sysroots/x86_64-pokysdk-linux/usr/lib/) Additional LDLIBS (modify the cross-compiler paths according to your installation directory)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-ethernet-usage/1724823813521_82beb1ee_a168_49bc_9807_22f14bcf01e8.webp)

c. Add the `brctl` option
---> Networking Utilities

        --->【*】brctl

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-ethernet-usage/1724827412084_6c3993b9_9a6b_43c6_89f3_38fcd41e6f05.png)

Configure additional tools as needed.

d. Cross-compile and copy to the board

After modification, run the following command to compile:

```text
make
make install
```

Copy the generated `busybox` from `_install/bin` to `/bin/` on the development board. It is recommended to rename the original `busybox` first.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-ethernet-usage/1724823813747_7576bc4d_e8db_4275_a28e_dcb33a532fe5.webp)

You can see that the `brctl` tool has been added.

### 4.3 Testing brctl with Network Interface Bridging

```text
busybox brctl addbr br0
busybox brctl stp br0 off
busybox brctl addif br0 eth0
busybox brctl addif br0 eth1
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-ethernet-usage/1724823813956_26813215_f30b_4343_91c0_26adf4c7b2b7.webp)

```text
ifconfig eth1 down
ifconfig eth0 down
ifconfig eth0 0.0.0.0 up
ifconfig eth1 0.0.0.0 up
ifconfig br0 192.168.0.1 up
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-ethernet-usage/1724823814187_5047f81b_b445_4cc5_8a0f_9a0cbda58a47.webp)

Devices connected to the two network interfaces can now ping each other (they must be on the same subnet).

## 5. Assigning Multiple IP Addresses to One Network Interface

### 5.1 Setting via Commands

By default, one network interface corresponds to one IP address. You can view or set the IP address with the `ifconfig` command.

```text
root@fl-imx6ull:~# ifconfig eth0 192.168.0.22
root@fl-imx6ull:~# ifconfig eth0
eth0      Link encap:Ethernet  HWaddr e6:99:d4:96:f9:4b
          inet addr:192.168.0.232  Bcast:192.168.0.255  Mask:255.255.255.0
          UP BROADCAST MULTICAST  MTU:1500  Metric:1
          RX packets:0 errors:0 dropped:0 overruns:0 frame:0
          TX packets:0 errors:0 dropped:0 overruns:0 carrier:0
          collisions:0 txqueuelen:1000
          RX bytes:0 (0.0 B)  TX bytes:0 (0.0 B)
```

To assign multiple IP addresses to one interface, use the following method:

```text
root@fl-imx6ull:~# ifconfig eth0:1 192.168.1.22
root@fl-imx6ull:~# ifconfig
eth0      Link encap:Ethernet  HWaddr e6:99:d4:96:f9:4b
          inet addr:192.168.0.22  Bcast:192.168.0.255  Mask:255.255.255.0
          UP BROADCAST MULTICAST  MTU:1500  Metric:1
          RX packets:0 errors:0 dropped:0 overruns:0 frame:0
          TX packets:0 errors:0 dropped:0 overruns:0 carrier:0
          collisions:0 txqueuelen:1000
          RX bytes:0 (0.0 B)  TX bytes:0 (0.0 B)

eth0:1    Link encap:Ethernet  HWaddr e6:99:d4:96:f9:4b
          inet addr:192.168.1.22  Bcast:192.168.1.255  Mask:255.255.255.0
          UP BROADCAST MULTICAST  MTU:1500  Metric:1
......
```

Devices on both subnets can now be pinged.

```text
root@fl-imx6ull:~# ping 192.168.0.72
PING 192.168.0.72 (192.168.0.72) 56(84) bytes of data.
64 bytes from 192.168.0.72: icmp_seq=1 ttl=128 time=0.775 ms
64 bytes from 192.168.0.72: icmp_seq=2 ttl=128 time=0.652 ms
^C
--- 192.168.0.72 ping statistics ---
2 packets transmitted, 2 received, 0% packet loss, time 1001ms
rtt min/avg/max/mdev = 0.652/0.713/0.775/0.067 ms
root@fl-imx6ull:~# ping 192.168.1.72
PING 192.168.1.72 (192.168.1.72) 56(84) bytes of data.
64 bytes from 192.168.1.72: icmp_seq=1 ttl=128 time=0.932 ms
64 bytes from 192.168.1.72: icmp_seq=2 ttl=128 time=0.624 ms
64 bytes from 192.168.1.72: icmp_seq=3 ttl=128 time=0.601 ms
^C
--- 192.168.1.72 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2002ms
rtt min/avg/max/mdev = 0.601/0.719/0.932/0.150 ms
```

### 5.2 Setting via Configuration Files

The network interface configuration file is as follows:

```text
/etc/network/interfaces
```

Modify the configuration file as follows:

```text
......
auto eth0
#iface eth0 inet dhcp
iface eth0 inet static
address 192.168.0.232
netmask 255.255.255.0
gateway 192.168.0.1
broadcast 192.168.0.255

auto eth0:1
iface eth0:1 inet static
address 192.168.1.232
netmask 255.255.255.0
gateway 192.168.1.1
......
```

After reboot, you can see the IP addresses of both subnets; the test method is the same as in the previous section.

```text
root@fl-imx6ull:~# ifconfig
eth0      Link encap:Ethernet  HWaddr e6:99:d4:96:f9:4b
          inet addr:192.168.0.232  Bcast:192.168.0.255  Mask:255.255.255.0
          inet6 addr: fe80::e499:d4ff:fe96:f94b/64 Scope:Link
          UP BROADCAST RUNNING MULTICAST  MTU:1500  Metric:1
          RX packets:40 errors:0 dropped:4 overruns:0 frame:0
          TX packets:35 errors:0 dropped:0 overruns:0 carrier:0
          collisions:0 txqueuelen:1000
          RX bytes:4035 (3.9 KiB)  TX bytes:5845 (5.7 KiB)

eth0:1    Link encap:Ethernet  HWaddr e6:99:d4:96:f9:4b
          inet addr:192.168.1.232  Bcast:192.168.1.255  Mask:255.255.255.0
          UP BROADCAST RUNNING MULTICAST  MTU:1500  Metric:1
......
```

If you found this document helpful, please give it a like.
