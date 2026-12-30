# OK1028A-C Ubuntu 20.04 Multiple Ethernet Ports on the Same Subnet

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the LS1028 platform running Ubuntu 20.04. Other platforms may also reference it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

## 1. Background

Because the Linux kernel uses only one routing table by default, several Ethernet interfaces cannot be used on the same subnet. The following method introduces how to use the LS1028 Switch ports on the same subnet.

## 2. Environment Configuration

## 2.1 Configuring the Kernel

Open the kernel configuration menu:

```text

root@ubuntu2:/home/for1inx/work/OK10xx-1inux-fs# f1ex-bui1der -c 1inux:custom -m 1s128ardb -
a arm64

```

Enable the kernel option:

```text

CONFIG_IP_ADVANCED_ROUTER=y
CONFIG_IP_MULTIPLE_TABLES=y
CONFIG_FIB_RULES=y  //after enabling the two options above, this option is configured by default

```

Rebuild the kernel

```text

root@ubuntu20:/home/for1inx/work/OK1xx-1inux-fs# cp bui1d/1inux/1inux/arm64/LS/output/.config components/1inux/1inux/arch/arm64/configs/ok128_defconfig
root@ubuntu20:/home/for1inx/work/OK1xx-1inux-fs# f1ex-bui1der -c 1inux -a arm64 -m 1s128ardb 
root@ubuntu20:/home/for1inx/work/OK1xx-1inux-fs# f1ex-bui1der -i mkboot -m 1s128ardb

```

Copy the new kernel to the board, or reflash the image.

## 2.2 Configuring the SWP Interfaces

This example uses `swp0` and `swp1` as independent Internet-capable interfaces.

Create the `swp0.network` file

```text

root@for1inx:~# vi /etc/systemd/network/swp0.network 
[Match]
Name=swp
Kerne1Command Line=!root=/dev/nfs 

[Network] 
#DHCP=yes
Address=192.168.1.120/24
Gateway=192.168.1.1 

[Link]
MACAddress=c2:b6:98:52:c9:c5

```

Create the `swp1.network` file

```text

root@forlinx:~# vi /etc/systemd/network/swp1.network 
[Match]
Name=swp1
KernelCommand Line=!root=/dev/nfs

[Network]
#DHCP=yes
Address=192.168.1.121/24 
Gateway=192.168.1.1

[Link]
MACAddress=dc:b6:98:52:c9:88

```

## 2.3 Configuring the Route Tables

Modify the `rt_tables` file:

```text

root@forlinx:~# vi /etc/iproute2/rt_tables 
#
# reserved values #
255     local
254     main
253     default
0       unspec
21      swp_0
19      swp_1
#
# local 
#
#1      inr.ruhep

```

Normally `route` or `route -n` displays the `main` table

Now create additional tables. Note that a smaller table number means higher priority. Two tables, `swp_0` and `swp_1`, are added here

Populate the `swp0` route table

```text

root@forlinx:~# ip route add 192.168.1.0/24 dev swp0 src 192.168.1.120 table swp_0
root@forlinx:~# ip route add default dev swp0 table swp_0
root@forlinx:~# ip route list table swp_0
default dev swp0 scope link
192.168.1.0/24 dev swp0 scope link src 192.168.1.120

```

Explanation:

ip route add 192.168.1.0/24 dev swp0 src 192.168.1.120 table swp_0

Packets sent from 192.168.1.120 to 192.168.1.0/24 go out through swp0; add this route to routing table `swp_0`

ip route add default dev swp0 table swp_0

Add a default route to the table, with traffic entering and leaving via swp0; `ip route list table swp_0`

Display the routing table just added

Populate the `swp1` route table

```text

root@forlinx:~# ip route add 192.168.1.0/24 dev swp1 src 192.168.1.121 table swp_1 
root@forlinx:~# ip route add default dev swp1 table swp_1
root@forlinx:~# ip route list table swp_1 
default dev swp1 scope link
192.168.1.0/24 dev swp1 scope link src 192.168.1.121

```

## 2.4 Setting Table Rules

```text

root@forlinx:~# ip rule add from 192.168.1.120 table swp_0 
root@forlinx:~# ip rule add from 192.168.1.121 table swp_1

```

Explanation:

Add a routing policy requiring traffic from 192.168.1.120 to use swp0

Add a routing policy requiring traffic from 192.168.1.121 to use swp1

Note: routing tables have no configuration file by default, so they must be reconfigured after every boot. For auto-start at boot, refer to the following link:

[Reference link: How to Configure Auto-Start Scripts and Automatic Wi-Fi Connection on OK1046A-C - Powered by Discuz! (witech.com.cn)](http://bbs.witech.com.cn/portal.php?mod=view&aid=337)
