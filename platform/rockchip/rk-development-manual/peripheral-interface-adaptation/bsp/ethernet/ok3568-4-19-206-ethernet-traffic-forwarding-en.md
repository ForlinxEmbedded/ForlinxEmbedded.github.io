# OK3568 4.19.206 Ethernet Traffic Forwarding

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 10/01/2025 | V1.0 | Initial release |

## Overview

This article presents a traffic forwarding solution for Ethernet.

Requirement: The RK3568 uses eth1 to forward the traffic received via 4G or Wi-Fi to the network port of the slave device.

Hardware platform: The slave computer is connected to the Ethernet port of 3568 eth1 via an Ethernet cable, and 3568 needs to ensure that wlan0 or usb0 can access the network.

## I. Solution
### 1.1. 3568 Configuration
```shell
eth1 ip:192.168.42.5 wlan0 ip:192.168.0.100

echo 1 > /proc/sys/net/ipv4/ip_forward
iptables -F
iptables -X
iptables -Z
iptables -t nat -A POSTROUTING -s 192.168.42.0/24 -o usb0 -j SNAT --to-source 192.168.0.100
ip rule add from all lookup main pref 9000
# If it is an Android system, a default route also needs to be added. The Android system will not add a default route.
busybox route del default
busybox route add default gw <gateway of wlan0> dev wlan0
busybox route add default gw <gateway of usb0> dev usb0
```

+ `iptables -F`: Clear all iptables rules, including default rules and custom rules.
+ `iptables -X`: Delete all custom iptables chains.
+ `iptables -Z`: Resets all counters to zero to start counting again.
+ The following two commands: The first command performs SNAT translation on traffic with a source address of 192.168.42.0/24 through the wlan0 interface, and the source address is changed to 192.168.0.100. The second command uses the MASQUERADE option to perform NAT translation on all traffic leaving through the wlan0 interface to hide the real IP address of the internal network.

## 1.2. Lower Computer: 3588 Configuration
```shell
The IP also needs to be set to the 3568 subnet, and the default route of eth0 also needs to be set to the IP of 3568eth1.
root@ok3588:~# busybox route -n
Kernel IP routing table
Destination     Gateway         Genmask         Flags Metric Ref    Use Iface
0.0.0.0         192.168.42.5    0.0.0.0         UG    0      0        0 eth0
172.17.0.0      0.0.0.0         255.255.0.0     U     0      0        0 docker0
192.168.42.0    0.0.0.0         255.255.255.0   U     0      0        0 eth0
```

In this way, 3588 can access the Internet through the eth1 of 3568.

## Understanding ping -I
```shell
iptables -t nat -A POSTROUTING -s 192.168.42.0/24 -o wlan0 -j SNAT --to-source 192.168.0.100

The above rule is SNAT, which is applied after the routing table rules, so all outgoing packets must first match the routing table before this rule is applied.
First, understand what this rule means: "Perform source address translation on packets with a source address in the 192.168.42.0/24 subnet that are outbound through the wlan0 interface, changing the source IP address to 192.168.0.102."

-n converts text to numerical information for printing
console:/ # busybox route -n
Kernel IP routing table
Destination     Gateway         Genmask         Flags Metric Ref    Use Iface
192.168.0.0     0.0.0.0         255.255.255.0   U     0      0        0 wlan0
192.168.42.0    0.0.0.0         255.255.255.0   U     0      0        0 eth1

Next, let's understand the differences between the two types of ping mentioned above:
1, ping -I 192.168.42.5 8.8.8.8
The command "ping -I 192.168.42.5 8.8.8.8" means sending a packet to the destination address 8.8.8.8 using the IP address 192.168.42.5 as the source address. This is contingent upon the local machine being configured with the IP address 192.168.42.5; otherwise, the operation will fail. However, this command does not specify the network interface to be used.
Therefore, when this command is sent, it first matches the routing table rules. Upon seeing that it is a packet destined for 8.8.8.8, it directly matches the first entry in the routing table. Moreover, according to the routing table rules, the interface used is also wlan0. Consequently, the iptables rules set above are applied, resulting in the transmission of a packet from wlan0 with a source IP address of 192.168.0.102. In fact, the -I parameter is not very useful in this environment. There is not much difference from ping -I wlan0 8.8.8.8.

2, ping -I eth1 8.8.8.8
ping -I eth1 8.8.8.8 means sending a packet to the destination address 8.8.8.8 using the eth1 interface.
When this command is used to send data, it first matches the routing table rules, and the packet is sent to 8.8.8.8. At this point, the address to be sent cannot be found in the routing table, so the connection fails.
```
