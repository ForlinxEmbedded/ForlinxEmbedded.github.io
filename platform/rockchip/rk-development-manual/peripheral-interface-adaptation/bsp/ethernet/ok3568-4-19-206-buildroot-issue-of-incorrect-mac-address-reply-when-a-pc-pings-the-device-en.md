# OK3568 4.19.206 Buildroot Issue of Incorrect MAC Address Reply When a PC Pings the Device

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/12/2024 | V1.0 | Initial release |

## Issue of Incorrect MAC Address Reply When PC Pings Device

Solve the problem of incorrect Mac address reply when pinging devices from a computer.

**Problem**

1\. IP Configuration for PC and Board

PC side configures multiple IPs: 192.168.31.11 and 192.168.36.11

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_Issue_of_Incorrect_MAC_Address_Reply_When_PC_Pings_Device/1732583775787_d68d4883_50af_4567_863f_63ae849b1b5a.png)

Device side IP configuration:

eth2 : 192.168.31.10

eth3 : 192.168.36.10

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_Issue_of_Incorrect_MAC_Address_Reply_When_PC_Pings_Device/1732583974502_646ec277_526b_439f_956b_c75816cf23d4.png)

2\. Connection Setup Problem

A local network is created using a router, with the PC connected and one network port of the device connected. For example, eth2 is connected to the local network, while eth3 is not.

Use the PC to ping eth3, which is not connected to the local network.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_Issue_of_Incorrect_MAC_Address_Reply_When_PC_Pings_Device/1732586293318_312fe718_5a2e_445b_90ca_15c7fbdc5ada.png)

**Issues Encountered**

Normally, if the ARP cache does not store the MAC and IP mapping, a broadcast message is sent to locate the device with that IP, and the device responds with its MAC address. However, when the PC pings the IP 192.168.36.10, the MAC address captured in the response is that of eth2, which is connected to the local network.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_Issue_of_Incorrect_MAC_Address_Reply_When_PC_Pings_Device/1732587129047_e91173e4_dd16_479c_9d91_41b687e04a79.png)

After using ifconfig eth2 -arp to disable ARP forwarding on eth2, pinging 192.168.36.10 again revealed that the incorrect MAC address was no longer being responded to in the captured packets. However, eth2 became unpingable, making this method impractical.

**Solution:**

Then look at what the values in the/proc/sys/net/IPv4/conf/eth2/ARP _ ignore file mean.

0：Default behavior. The interface responds to all ARP requests, regardless of whether the target IP address is within the interface’s network;

1: Responds only to ARP requests where the target IP address is within the network range of the interface;

2: Responds when the target IP address is the address of this interface, but only under the condition that the target IP address is directly connected;

3: Responds to ARP requests when the target address is the address of the interface and the address belongs to the network of that interface;

Use the cat command in the command line to check the current value of this file:

```text
[root@ok3568:/]# cat /proc/sys/net/ipv4/conf/eth2/arp_ignore
0
```

Change this value to 1, and then follow the aforementioned method to perform the operation. After that, it is found that there are no incorrect MAC address responses anymore.

```text
[root@ok3568:/]# echo 1 >  /proc/sys/net/ipv4/conf/eth2/arp_ignore
[root@ok3568:/]# cat /proc/sys/net/ipv4/conf/eth2/arp_ignore
1
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_Issue_of_Incorrect_MAC_Address_Reply_When_PC_Pings_Device/1732587439246_4e47b50d_3057_4f24_9fb8_7f3778d89178.png)
