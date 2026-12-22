# OK3568 4.19.206 Buildroot Bonding Network Interfaces

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 19/12/2025 | V1.0 | Initial release |

## Overview

This article provides a solution for bonding network interfaces.

<font style="color:#DF2A3F;"> This article explains how to connect to the internet using both a wireless network adapter and a wired network adapter simultaneously. It is necessary to ensure that the wired network adapter and the wireless network adapter are on the same network segment.</font>

### 1.1 Introduction to Boing
In complex network environments, Linux offers Bonding technology to enhance bandwidth, load balancing, and redundancy. Bonding technology allows multiple physical network interfaces to be bonded together to form a single logical interface, improving network performance and availability.

Bonding has seven operating modes

| Common Name | Configuration Overview | English Name | Chinese Name | Explanation |
| :---: | :---: | :---: | :---: | --- |
| bond0 | balance-rr | Round-robin policy | Round-robin policy | Data packets are transmitted sequentially until the last one is transmitted. This mode provides load balancing and fault tolerance. |
| bond1 | active-backup | Active-backup policy | Active-backup policy | Only one device is active. If one fails, the other immediately switches from backup to primary device. The MAC address is externally visible. This mode provides fault tolerance. |
| bond2 | balance-xor | XOR policy |    Balance policy | Transmission selects the transmission device based on the Boolean value of (source MAC address xor destination MAC address) mod number of devices. This mode provides load balancing and fault tolerance. |
| bond3 | broadcast | Broadcast policy | Broadcast policy | Transmits all packets to all devices. This mode provides fault tolerance. |
| bond4 | 802.3ad |    IEEE 802.3ad Dynamic link aggregation | IEEE 802.3ad Dynamic Link Aggregation | Creates an aggregation group that shares the same speed and duplex settings. This mode provides fault tolerance. Each device requires driver-based speed renegotiation and full-duplex support; if a switch is used, the switch must also have 802.3ad mode enabled. |
| bond5 | balance-tlb | Adaptive transmit load balancing | Adaptive transmit load balancing | Channel bonding does not require dedicated switch support. Outgoing traffic is distributed to each device based on the current load. Reception is handled by the current device. If the receiving device cannot transmit, another device takes over the MAC address that the current device is handling. |
| bond6 | balance-alb | Adaptive load balancing | Adapter load balancing | Includes mode5, where the received load is determined by ARP negotiation. The bonding driver intercepts ARP requests sent by the local system and replaces the original address of the slave device with one of the hardware addresses. It's like different people on the server using different hardware addresses. |


### 1.2 Implementing Dual NIC Bonding on OK3568 Linux 4.19
#### 1) System Configuration:
1. Bond technology relies on kernel bonding, and we compile bonding into the kernel.

We choose to compile bond into the kernel in the kernel configuration.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/ethernet/ok3568-4-19-206-buildroot-bonding-network-interfaces-en/1722327577591_d9847d03_c74c_486d_9bfb_3a3d5abfde20.png)

2. In order for the bond to work properly, the ifenslave tool must be installed. This tool binds two or more network interfaces to a single channel. If this tool is not installed, the bond will not be able to start and will remain in the down state.

We make the following configurations in the file system:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/ethernet/ok3568-4-19-206-buildroot-bonding-network-interfaces-en/1722327664094_9fe360bb_6836_43c5_b49c_d736f6342b48.png)

Recompile the kernel and file system and flash them onto the development board.

#### 2) Development Board Configuration
Enter the following code in the debugger

```shell
[root@ok3568:/]# vi /etc/network/interfaces   //Modify the network configuration file of the development board
```

The revised document is as follows:

```shell
auto lo
iface lo inet loopback				// Local loopback interface, used for testing and internal communication

#Configure eth0 network interface card
auto eth0									
iface eth0 inet manual				// Manually enter IP
# Add eth0 and eth1 to the logical bonding device bond0
bond-master bond0

auto eth1											// Same as eth0


iface eth1 inet manual
bond-master bond0

auto bond0										//Configure logical bond0
iface bond0 inet static				//Set a static IP address, which is 172.16.0.177 here
address 172.16.0.177					//Set IP address
netmask 255.255.0.0						//Set subnet mask
gateway 172.16.0.218					//Set gateway
bond-slaves eth0 eth1					//Set eth0 and eth1 as slave interfaces of the virtual interface bond0
bond-mode balance-rr					//Set the working mode of bond0 to load balancing (balance-rr), and all connected members will send data in round-robin fashion
bond-miimon 100								// miimon stands for Monitor Interval Mode, sets the interval for checking member status to 100 milliseconds

```

After saving and exiting, restart the development board, then enter the following command in the development board.

```shell
[root@ok3568:/]# ifenslave bond0 eth0 eth1			//Bind eth0 and eth1 to the bond0 interface
[  454.354090] RTL8211F Gigabit Ethernet stmmac-0:00: attached PHY driver [RTL8211F Gigabit Ethernet] (mii_bus:phy_addr=stmmac-0:00, irq=POLL)
[  454.366041] dwmac4: Master AXI performs any burst length
[  454.366083] rk_gmac-dwmac fe2a0000.ethernet eth0: No Safety Features support found
[  454.366116] rk_gmac-dwmac fe2a0000.ethernet eth0: IEEE 1588-2008 Advanced Timestamp supported
[  454.366493] rk_gmac-dwmac fe2a0000.ethernet eth0: registered PTP clock
[  454.367537] bond0: Enslaving eth0 as an active interface with an up link
[  454.367827] IPv6: ADDRCONF(NETDEV_CHANGE): bond0: link becomes ready
[  454.437343] RTL8211F Gigabit Ethernet stmmac-1:00: attached PHY driver [RTL8211F Gigabit Ethernet] (mii_bus:phy_addr=stmmac-1:00, irq=POLL)
[  454.448759] dwmac4: Master AXI performs any burst length
[  454.448799][root@ok3568:/]#  rk_gmac-dwmac fe010000.ethernet eth1: No Safety Features support found
[  454.448828] rk_gmac-dwmac fe010000.ethernet eth1: IEEE 1588-2008 Advanced Timestamp supported
[  454.449131] rk_gmac-dwmac fe010000.ethernet eth1: registered PTP clock
[  454.450170] bond0: Enslaving eth1 as an active interface with an up link

```

At this point, both network ports can communicate with the computer.

```shell
[root@ok3568:/]# ping 172.16.0.77
PING 172.16.0.77 (172.16.0.77) 56(84) bytes of data.
64 bytes from 172.16.0.77: icmp_seq=1 ttl=128 time=0.497 ms
64 bytes from 172.16.0.77: icmp_seq=2 ttl=128 time=0.676 ms
64 bytes from 172.16.0.77: icmp_seq=3 ttl=128 time=0.587 ms
64 bytes from 172.16.0.77: icmp_seq=4 ttl=128 time=0.669 ms
64 bytes from 172.16.0.77: icmp_seq=5 ttl=128 time=0.622 ms
64 bytes from 172.16.0.77: icmp_seq=6 ttl=128 time=0.616 ms
^C
--- 172.16.0.77 ping statistics ---
6 packets transmitted, 6 received, 0% packet loss, time 5045ms
rtt min/avg/max/mdev = 0.497/0.611/0.676/0.061 ms
[root@ok3568:/]# [  662.174065] rk_gmac-dwmac fe010000.ethernet eth1: Link is Down
[  665.134337] rk_gmac-dwmac fe2a0000.ethernet eth0: Link is Up - 1Gbps/Full - flow control rx/tx

[root@ok3568:/]# ping 172.16.0.77
PING 172.16.0.77 (172.16.0.77) 56(84) bytes of data.
64 bytes from 172.16.0.77: icmp_seq=1 ttl=128 time=0.503 ms
64 bytes from 172.16.0.77: icmp_seq=2 ttl=128 time=0.736 ms
64 bytes from 172.16.0.77: icmp_seq=3 ttl=128 time=0.603 ms
^C
--- 172.16.0.77 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 2002ms
rtt min/avg/max/mdev = 0.503/0.614/0.736/0.095 ms
```

#### 3) This article also describes how to implement a binding policy for wireless and wired network adapters. You need to configure automatic Wi-Fi connection; see the link at the end of the article for configuration instructions.
Based on Linux 4.19.206, the reference interface is as follows:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/ethernet/ok3568-4-19-206-buildroot-bonding-network-interfaces-en/1732859653090_fbb74763_d81e_48e1_b92b_d0200a1a7e88.png)

[OK3568 4.19.206 Buildroot Configuring Static IP for WiFi and Auto-Connecting at Boot](https://forlinx-book.yuque.com/rh74yu/rkword/lfqcvv26v60xgkhr)

### 1.3 Internet Speed Test
Both 3568s perform Mode 4 dynamic link aggregation bonding of bond NICs.

Using the iperf3 tool:

3568a and 3568b are connected using a single network cable:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/ethernet/ok3568-4-19-206-buildroot-bonding-network-interfaces-en/1733465871352_2e185e81_c7ec_430b_a7b2_3a1fb4632e30.png)

3568a and 3568b are connected using two network cables:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/ethernet/ok3568-4-19-206-buildroot-bonding-network-interfaces-en/1733465842424_e5102706_abfb_49f7_a221_a5b1ccd9d105.png)

Visible bandwidth aggregation is achieved.
