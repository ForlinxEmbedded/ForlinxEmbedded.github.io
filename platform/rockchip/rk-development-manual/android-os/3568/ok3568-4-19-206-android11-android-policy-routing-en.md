# OK3568 4.19.206 Android 11 Policy Routing

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## 1. Overview

The system maintains multiple routing tables and one policy table. The policy table defines the usage policies of each routing table, and each policy contains a priority.

## 2. Policy Table

```shell
130|root@bcm_platform:/ # ip rule list
0:  from all lookup local 
9999:   from all lookup 1 
10000:  from all fwmark 0xc0000/0xd0000 lookup legacy_system 
13000:  from all fwmark 0x10063/0x1ffff lookup local_network 
13000:  from all fwmark 0x10064/0x1ffff lookup eth2.2 
14000:  from all oif eth2.2 lookup eth2.2 
15000:  from all fwmark 0x0/0x10000 lookup legacy_system 
16000:  from all fwmark 0x0/0x10000 lookup legacy_network 
17000:  from all fwmark 0x0/0x10000 lookup local_network 
19000:  from all fwmark 0x64/0x1ffff lookup eth2.2 
22000:  from all fwmark 0x0/0xffff lookup eth2.2 
23000:  from all fwmark 0x0/0xffff uidrange 0-0 lookup main 
32000:  from all unreachable
```

**The starting number is the priority; the smaller the number, the higher the priority.**

Rule 0 is the system default and cannot be changed. Rule 0 is:

```shell
0: from all lookup local
```

This means that all connections first traverse the **local** table.

## 3. Routing Tables

To view the routing rules in a routing table:

```shell
ip route list table [ID]
```

```shell
root@bcm_platform:/ # ip route list table 254
default via 192.168.31.1 dev eth2.2  metric 207 
192.168.0.0/24 dev eth2  proto kernel  scope link  src 192.168.0.200 
192.168.17.0/24 dev eth2.3  proto kernel  scope link  src 192.168.17.10 
192.168.31.0/24 dev eth2.2  proto kernel  scope link  src 192.168.31.104  metric 207 
192.168.100.1 via 192.168.0.1 dev eth2
```

Android supports a maximum of 255 routing tables.

There are three default routing tables: 253 (`default`), 254 (`main`), and 255 (`local`).

The rules contained in `main` are those printed by **`busybox route -n`**.

Since the highest-priority rule is

```plain
0: from all lookup local
```

all connections first traverse the `local` table.

Contents of the `local` table:

```shell
root@bcm_platform:/ # ip route list table local                                
broadcast 127.0.0.0 dev lo  proto kernel  scope link  src 127.0.0.1 
local 127.0.0.0/8 dev lo  proto kernel  scope host  src 127.0.0.1 
local 127.0.0.1 dev lo  proto kernel  scope host  src 127.0.0.1 
broadcast 127.255.255.255 dev lo  proto kernel  scope link  src 127.0.0.1 
broadcast 192.168.0.0 dev eth2  proto kernel  scope link  src 192.168.0.200 
local 192.168.0.200 dev eth2  proto kernel  scope host  src 192.168.0.200 
broadcast 192.168.0.255 dev eth2  proto kernel  scope link  src 192.168.0.200 
broadcast 192.168.17.0 dev eth2.3  proto kernel  scope link  src 192.168.17.10 
local 192.168.17.10 dev eth2.3  proto kernel  scope host  src 192.168.17.10 
broadcast 192.168.17.255 dev eth2.3  proto kernel  scope link  src 192.168.17.10 
broadcast 192.168.31.0 dev eth2.2  proto kernel  scope link  src 192.168.31.104 
local 192.168.31.104 dev eth2.2  proto kernel  scope host  src 192.168.31.104 
broadcast 192.168.31.255 dev eth2.2  proto kernel  scope link  src 192.168.31.104
```

Compare with the routing information in **`busybox route -n`** that **actually takes effect**.

```shell
root@bcm_platform:/ # busybox route -n                                         
Kernel IP routing table
Destination     Gateway         Genmask         Flags Metric Ref    Use Iface
0.0.0.0         192.168.31.1    0.0.0.0         UG    207    0        0 eth2.2
192.168.0.0     0.0.0.0         255.255.255.0   U     0      0        0 eth2
192.168.17.0    0.0.0.0         255.255.255.0   U     0      0        0 eth2.3
192.168.31.0    0.0.0.0         255.255.255.0   U     0      0        0 eth2.2
192.168.31.0    0.0.0.0         255.255.255.0   U     207    0        0 eth2.2
192.168.100.1   192.168.0.1     255.255.255.255 UGH   0      0        0 eth2
```

**As can be seen, most statements in `local` are actually meaningless.**

## 4. Policy

Use `eth2.2` as the external network interface, configured as follows.

```shell
root@bcm_platform:/ # busybox ifconfig                                         
eth2      Link encap:Ethernet  HWaddr 02:BC:18:00:C3:49  
          inet addr:192.168.0.200  Bcast:192.168.0.255  Mask:255.255.255.0
          UP BROADCAST RUNNING MULTICAST  MTU:1500  Metric:1
          RX packets:2363 errors:0 dropped:132 overruns:0 frame:0
          TX packets:1033 errors:0 dropped:0 overruns:0 carrier:0
          collisions:0 txqueuelen:1000 
          RX bytes:525390 (513.0 KiB)  TX bytes:85757 (83.7 KiB)

eth2.2    Link encap:Ethernet  HWaddr 00:10:18:00:C3:48  
          inet addr:192.168.31.104  Bcast:192.168.31.255  Mask:255.255.255.0
          UP BROADCAST RUNNING MULTICAST  MTU:1500  Metric:1
          RX packets:535 errors:0 dropped:18 overruns:0 frame:0
          TX packets:910 errors:0 dropped:0 overruns:0 carrier:0
          collisions:0 txqueuelen:0 
          RX bytes:84495 (82.5 KiB)  TX bytes:71811 (70.1 KiB)

eth2.3    Link encap:Ethernet  HWaddr 02:BC:18:00:C3:50  
          inet addr:192.168.17.10  Bcast:192.168.17.255  Mask:255.255.255.0
          UP BROADCAST RUNNING MULTICAST  MTU:1500  Metric:1
          RX packets:0 errors:0 dropped:0 overruns:0 frame:0
          TX packets:8 errors:0 dropped:0 overruns:0 carrier:0
          collisions:0 txqueuelen:0 
          RX bytes:0 (0.0 B)  TX bytes:648 (648.0 B)

lo        Link encap:Local Loopback  
          inet addr:127.0.0.1  Mask:255.0.0.0
          UP LOOPBACK RUNNING  MTU:65536  Metric:1
          RX packets:6 errors:0 dropped:0 overruns:0 frame:0
          TX packets:6 errors:0 dropped:0 overruns:0 carrier:0
          collisions:0 txqueuelen:0 
          RX bytes:566 (566.0 B)  TX bytes:566 (566.0 B)
```

```shell
root@bcm_platform:/ # busybox route -n                                         
Kernel IP routing table
Destination     Gateway         Genmask         Flags Metric Ref    Use Iface
0.0.0.0         192.168.31.1    0.0.0.0         UG    207    0        0 eth2.2
192.168.0.0     0.0.0.0         255.255.255.0   U     0      0        0 eth2
192.168.17.0    0.0.0.0         255.255.255.0   U     0      0        0 eth2.3
192.168.31.0    0.0.0.0         255.255.255.0   U     0      0        0 eth2.2
192.168.31.0    0.0.0.0         255.255.255.0   U     207    0        0 eth2.2
192.168.100.1   192.168.0.1     255.255.255.255 UGH   0      0        0 eth2
```

The above configuration is fine from the perspective of ordinary Linux routing, but `192.168.0.1` cannot be pinged.

Cause:

> The configuration in `busybox route -n` is actually the configuration of the `main` table, whose policy priority is very low.

```plain
root@bcm_platform:/ # ip rule list
0:  from all lookup local 
9999:   from all lookup 1 
10000:  from all fwmark 0xc0000/0xd0000 lookup legacy_system 
13000:  from all fwmark 0x10063/0x1ffff lookup local_network 
13000:  from all fwmark 0x10064/0x1ffff lookup eth2.2 
14000:  from all oif eth2.2 lookup eth2.2 
15000:  from all fwmark 0x0/0x10000 lookup legacy_system 
16000:  from all fwmark 0x0/0x10000 lookup legacy_network 
17000:  from all fwmark 0x0/0x10000 lookup local_network 
19000:  from all fwmark 0x64/0x1ffff lookup eth2.2 
22000:  from all fwmark 0x0/0xffff lookup eth2.2 
23000:  from all fwmark 0x0/0xffff uidrange 0-0 lookup main 
32000:  from all unreachable
```

There are several policies about the `eth2.2` routing table whose priorities are all higher than the `main` table. Let us look at their routing rules.

```shell
130|root@bcm_platform:/ # ip route list table eth2.2
default via 192.168.31.1 dev eth2.2  proto static 
192.168.31.0/24 dev eth2.2  proto static  scope link
```

> As can be seen, this routing table has a default route configured. If you ping `192.168.0.1`, the system traverses the `eth2.2` table according to the priority rules, finds that it has a default route configured, and sends packets out through `eth2.2`, so the ping fails.

Solution:

> Since the routing rules in the `main` table are what we want, simply create a new routing table, copy the `main` table, and raise its priority.
>
> Command:

```shell
PREF=`ip rule list | busybox head -n 2 | busybox tail -n 1 | busybox awk '{print $1}' | busybox sed 's/://g'`
let PREF--
ip rule add from all table 1 pref ${PREF}
ip route add 192.168.0.0/24 via 192.168.0.1 dev eth2 table 1
```

## 5. Reference

[Android Policy Routing - OSCHINA - Chinese Open Source Technology Exchange Community](https://my.oschina.net/u/1397402/blog/736806)
