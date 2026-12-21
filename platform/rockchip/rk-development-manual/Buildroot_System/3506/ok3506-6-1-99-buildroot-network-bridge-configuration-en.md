# OK3506 6.1.99 Buildroot Network Bridge Configuration

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 30/01/2026 | V1.0 | Initial release |

## Background

Some users need to use the dual Ethernet ports of OK3506 to connect a PC and another device, with OK3506 acting as a bridge to enable network communication between them. This document provides the solution for that requirement. After the bridge is set up, devices connected to the two Ethernet ports of OK3506 can communicate with each other.

## 1. Source Modification

OK3506 does not include the bridge tool by default, so it must be added manually.

### 1.1 Configure Buildroot

```text
forlinx@Ubuntu:~/work/3506/git/OK3506-linux-source$ ./build.sh bconfig
Target packages > Networking applications > Select bridge-utils
```

![Selecting bridge-utils in Buildroot](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-network-bridge-configuration-en/1769736618366_4104d42e_ec08_439b_8d55_0664fa2304fc.png)

Or modify the Buildroot defconfig file directly:

```text
diff --git a/buildroot/configs/rockchip_ok3506_emmc_defconfig b/buildroot/configs/rockchip_ok3506_emmc_defconfig
index 081a7b363..257d0c383 100644
--- a/buildroot/configs/rockchip_ok3506_emmc_defconfig
+++ b/buildroot/configs/rockchip_ok3506_emmc_defconfig
@@ -64,6 +64,7 @@ BR2_PACKAGE_BLUEZ_ALSA_HCITOP=y
 BR2_PACKAGE_BLUEZ_TOOLS=y
 BR2_PACKAGE_BUSYBOX_CONFIG_FRAGMENT_FILES="board/rockchip/common/base/busybox.fragment"
 BR2_PACKAGE_BUSYBOX_SHOW_OTHERS=y
+BR2_PACKAGE_BRIDGE_UTILS=y
 BR2_PACKAGE_CAN_UTILS=y
 BR2_PACKAGE_COREUTILS=y
 BR2_PACKAGE_DHRYSTONE=y
```

### 1.2 Configure the Kernel

```text
forlinx@Ubuntu:~/work/3506/git/OK3506-linux-source$ ./build.sh kconfig
Networking support > Networking options > Select 802.1d Ethernet Bridging
```

![Selecting 802.1d Ethernet Bridging](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-network-bridge-configuration-en/1769736768840_b85059a6_a7bd_4524_ae41_3340d229d0da.png)

Or modify the kernel defconfig file directly:

```text
diff --git a/arch/arm/configs/OK3506-S_linux_defconfig b/arch/arm/configs/OK3506-S_linux_defconfig
index 2dedc717b..ac71297f9 100644
--- a/arch/arm/configs/OK3506-S_linux_defconfig
+++ b/arch/arm/configs/OK3506-S_linux_defconfig
@@ -100,6 +102,7 @@ CONFIG_IP_NF_TARGET_MASQUERADE=y
 CONFIG_IP_NF_TARGET_NETMAP=y
 CONFIG_IP_NF_TARGET_REDIRECT=y
 CONFIG_IP_NF_MANGLE=y
+CONFIG_BRIDGE=y
 CONFIG_CAN=y
 CONFIG_BT=y
 CONFIG_BT_RFCOMM=y
```

### 1.3 Build the Source

```text
forlinx@Ubuntu:~/work/3506/git/OK3506-linux-source$ ./build.sh
```

After the build, flash the newly generated `update.img`.

## 2. Operations on the Development Board

### 2.1 IP Addresses of Each Device

- PC: 172.20.2.60
- Development board A, eth0: 172.20.2.160
- Development board A, eth1: 172.20.3.100
- Other device B: 172.20.3.200

Wiring: the PC connects to eth0 of board A, and eth1 of board A connects to device B.

### 2.2 Procedure

1. Configure the development board:

```text
root@ok3506-buildroot:/# brctl addbr br0						// Create the bridge
root@ok3506-buildroot:/# ip link set br0 up						// Bring up the bridge
root@ok3506-buildroot:/# ip addr add 172.20.2.201/16 dev br0	// Configure the bridge IP
root@ok3506-buildroot:/# brctl addif br0 eth0					// Add eth0 to the bridge
[  182.812431] br0: port 1(eth0) entered blocking state
[  182.812589] br0: port 1(eth0) entered disabled state
root@ok3506-buildroot:/# [  182.813030] device eth0 entered promiscuous mode
[  182.813305] br0: port 1(eth0) entered blocking state
[  182.813349] br0: port 1(eth0) entered forwarding state

root@ok3506-buildroot:/# brctl addif br0 eth1					// Add eth1 to the bridge
[  194.359469] br0: port 2(eth1) entered blocking state
[  194.359621] br0: port 2(eth1) entered disabled state
root@ok3506-buildroot:/# [  194.359998] device eth1 entered promiscuous mode
root@ok3506-buildroot:/# 
root@ok3506-buildroot:/# ifconfig eth0 172.20.2.160				// Set eth0 IP
root@ok3506-buildroot:/# ifconfig eth1 172.20.3.100 			// Set eth1 IP
[  336.698711] rk_gmac-dwmac ff4d0000.ethernet eth1: Register MEM_TYPE_PAGE_POOL RxQ-0
[  336.700731] rk_gmac-dwmac ff4d0000.ethernet eth1: PHY [stmmac-1:01] driver [Generic PHY] (irq=POLL)
root@ok3506-buildroot:/# [  336.701384] dwmac4: Master AXI performs any burst length
[  336.701451] rk_gmac-dwmac ff4d0000.ethernet eth1: No Safety Features support found
[  336.701489] rk_gmac-dwmac ff4d0000.ethernet eth1: IEEE 1588-2008 Advanced Timestamp supported
[  336.701851] rk_gmac-dwmac ff4d0000.ethernet eth1: registered PTP clock
[  336.702933] rk_gmac-dwmac ff4d0000.ethernet eth1: configuring for phy/rmii link mode
[  336.704490] rk_gmac-dwmac ff4d0000.ethernet eth1: Link is Up - 100Mbps/Full - flow control rx/tx
[  336.705221] br0: port 2(eth1) entered blocking state
[  336.705281] br0: port 2(eth1) entered forwarding state

root@ok3506-buildroot:/# ifconfig 
br0       Link encap:Ethernet  HWaddr 86:C3:C3:2C:E8:96  
          inet addr:172.20.2.201  Bcast:0.0.0.0  Mask:255.255.0.0
          UP BROADCAST RUNNING MULTICAST  MTU:1500  Metric:1
          RX packets:336 errors:0 dropped:50 overruns:0 frame:0
          TX packets:2 errors:0 dropped:0 overruns:0 carrier:0
          collisions:0 txqueuelen:1000 
          RX bytes:50358 (49.1 KiB)  TX bytes:108 (108.0 B)

eth0      Link encap:Ethernet  HWaddr 86:C3:C3:2C:E8:96  
          inet addr:172.20.2.160  Bcast:172.20.255.255  Mask:255.255.0.0
          UP BROADCAST RUNNING MULTICAST  MTU:1500  Metric:1
          RX packets:423 errors:0 dropped:0 overruns:0 frame:0
          TX packets:0 errors:0 dropped:0 overruns:0 carrier:0
          collisions:0 txqueuelen:1000 
          RX bytes:65958 (64.4 KiB)  TX bytes:0 (0.0 B)
          Interrupt:56 Base address:0xe000 

eth1      Link encap:Ethernet  HWaddr 8A:C3:C3:2C:E8:96  
          inet addr:172.20.3.100  Bcast:172.20.255.255  Mask:255.255.0.0
          UP BROADCAST RUNNING MULTICAST  MTU:1500  Metric:1
          RX packets:0 errors:0 dropped:0 overruns:0 frame:0
          TX packets:7 errors:0 dropped:0 overruns:0 carrier:0
          collisions:0 txqueuelen:1000 
          RX bytes:0 (0.0 B)  TX bytes:1335 (1.3 KiB)
          Interrupt:58 Base address:0x4000 

lo        Link encap:Local Loopback  
          inet addr:127.0.0.1  Mask:255.0.0.0
          UP LOOPBACK RUNNING  MTU:65536  Metric:1
          RX packets:0 errors:0 dropped:0 overruns:0 frame:0
          TX packets:0 errors:0 dropped:0 overruns:0 carrier:0
          collisions:0 txqueuelen:1000 
          RX bytes:0 (0.0 B)  TX bytes:0 (0.0 B)

root@ok3506-buildroot:/# 
```

2. Test whether the development board can ping both devices:

```text
root@ok3506-buildroot:/# ping 172.20.2.60				// Ping the PC
PING 172.20.2.60 (172.20.2.60) 56(84) bytes of data.
64 bytes from 172.20.2.60: icmp_seq=1 ttl=128 time=0.646 ms
64 bytes from 172.20.2.60: icmp_seq=2 ttl=128 time=0.780 ms
64 bytes from 172.20.2.60: icmp_seq=3 ttl=128 time=0.735 ms
^C
--- 172.20.2.60 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 0ms
rtt min/avg/max/mdev = 0.646/0.720/0.780/0.055 ms

root@ok3506-buildroot:/# ping 172.20.3.200				// Ping device B
PING 172.20.3.200 (172.20.3.200) 56(84) bytes of data.
64 bytes from 172.20.3.200: icmp_seq=1 ttl=64 time=0.904 ms
64 bytes from 172.20.3.200: icmp_seq=2 ttl=64 time=0.915 ms
64 bytes from 172.20.3.200: icmp_seq=3 ttl=64 time=0.923 ms
^C
--- 172.20.3.200 ping statistics ---
3 packets transmitted, 3 received, 0% packet loss, time 0ms
rtt min/avg/max/mdev = 0.904/0.914/0.923/0.007 ms
```

3. From the PC, ping the development board and device B.

![PC pinging both devices](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-network-bridge-configuration-en/1769737318513_921102c6_a92a_454f_bb23_b61f14f67dbc.png)

4. From device B, ping the development board and the PC.

![Device B pinging both devices](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3506/ok3506-6-1-99-buildroot-network-bridge-configuration-en/1769737339229_b4237ec3_a581_4236_a67b_582e7cd72550.png)

If the pings above fail, disable the firewall on development board A:

```text
# Temporarily disable the firewall
iptables -F
```

Or try the following commands:

```text
brctl addbr br0
brctl stp br0 off
brctl addif br0 eth0
brctl addif br0 eth1
ifconfig eth0 down
ifconfig eth1 down
ifconfig eth0 172.20.2.160 up
ifconfig eth1 172.20.3.100 up
ifconfig br0 172.20.2.201 up
```
