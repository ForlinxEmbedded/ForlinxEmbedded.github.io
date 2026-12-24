# OK3568 4.19.206 Forlinx Desktop 20.04 Network Sharing via Bridge

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/12/2024 | V1.0 | Initial release |


## Overview

Both network interfaces on host A are physical network interfaces: one connects to host B, and the other connects to the upstream router and the internet. By creating a bridge between the two interfaces on host A, host B can access the internet through host A.

## 1. Introduction

This manual connects the `eth0` interface of the OK3568 development board to a switch and uses a network bridge to forward network access to `eth1`.

Tool used: `bridge-utils`.

## 2. Configuration Method

### 2.1 Open the Kernel Configuration in the VM

```text
forlinx@ubuntu18:~/3568-ubuntu/OK3568-linux-source$ cd kernel/
forlinx@ubuntu18:~/3568-ubuntu/OK3568-linux-source/kernel$ make ARCH=arm64 menuconfig
```text
Search for `bridge`, enable the options shown below, then save and exit.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-network-sharing-via-bridge-en/1738899041750_fafb5a80_be26_44d0_b020_b52b84b9fef9.png)

### 2.2 Override defconfig with the Saved .config and Rebuild the Kernel

```text
forlinx@ubuntu18:~/3568-ubuntu/OK3568-linux-source/kernel$ cp .config  arch/arm64/configs/OK3568-C-linux_defconfig		# Apply the graphical configuration
forlinx@ubuntu18:~/3568-ubuntu/OK3568-linux-source$ ./build.sh kernel  		# Build the kernel
```text
Flash the generated `boot.img` to the board separately.

### 2.3 Configure the Bridge on the Development Board

Connect `eth0` to the switch and configure `eth0` so that the development board can reach the external network:

```text
root@ok3568:/etc# ping www.forlinx.com
PING s-526319.gotocdn.com (211.149.226.120) 56(84) bytes of data.
64 bytes from 211.149.226.120: icmp_seq=1 ttl=54 time=32.7 ms
64 bytes from 211.149.226.120: icmp_seq=2 ttl=54 time=33.0 ms
64 bytes from 211.149.226.120: icmp_seq=3 ttl=54 time=89.8 ms
64 bytes from 211.149.226.120: icmp_seq=4 ttl=54 time=97.7 ms
64 bytes from 211.149.226.120: icmp_seq=5 ttl=54 time=76.4 ms
64 bytes from 211.149.226.120: icmp_seq=6 ttl=54 time=89.9 ms
```text
Install `bridge-utils` with `apt-get`:

```text
root@ok3568:/# apt-get update
root@ok3568:~# apt-get install bridge-utils
```text
Configure the bridge with `brctl`:

```text
root@ok3568:~# brctl addbr br0																# Create a new bridge named br0
root@ok3568:~# brctl stp br0 off															# Disable the Spanning Tree Protocol
root@ok3568:~# brctl addif br0 eth0														# Add eth0 to the bridge
root@ok3568:~# brctl addif br0 eth1														# Add eth1 to the bridge
root@ok3568:~# ifconfig eth0 0.0.0.0 up												# Interface has no IP address
root@ok3568:~# ifconfig eth1 0.0.0.0 up
root@ok3568:~# ifconfig br0 172.20.2.104 up										# Bring up the bridge with IP 172.20.2.104
root@ok3568:/etc# route add default gw 172.20.2.254						# Add the default gateway
```text
## 3. Verification

Connect a PC to the development board's `eth1` interface and verify that it can access the internet.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-network-sharing-via-bridge-en/1738911195208_016e6bee_1978_4794_ac50_aa3f7c465c7a.png)
