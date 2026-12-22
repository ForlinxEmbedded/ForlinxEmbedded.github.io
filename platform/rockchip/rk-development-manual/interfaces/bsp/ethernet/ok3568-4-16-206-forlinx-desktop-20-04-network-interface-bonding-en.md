# OK3568 4.16.206 Forlinx Desktop 20.04 Network Interface Bonding

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 07/01/2025 | V1.0 | Initial release |

## Overview

This article describes the steps for configuring the Bond function.

<font style="color:#DF2A3F;"> If you need to bind the wireless network adapter and the wired network adapter, the wired network and the wireless network should be in the same network segment. </font>

This article does not cover bond techniques and strategies. Please refer to [OK3568 4.19.206 Buildroot Bonding Network Interfaces](https://forlinx-book.yuque.com/rh74yu/rkword/ngci3eiry23bguvu).

The following shows how to configure a bond under netplan management:

### I. Enable kernel support for bonding
Virtual Machine

```plain
forlinx@ubuntu18:~/ubuntu20.04/OK3568-linux-source$ vi kernel/arch/arm64/configs/OK3568-C-linux_defconfig
```

Add Line

![Image](https://cdn.nlark.com/yuque/0/2024/png/46863139/1733283136003-862ae2c5-b5b7-4905-849a-1928fbd5f800.png)

Simply recompile the kernel and flash the boot.img step by step.

```plain
forlinx@ubuntu18:~/ubuntu20.04/OK3568-linux-source$ ./build.sh kernel
forlinx@ubuntu18:~/ubuntu20.04/OK3568-linux-source$ ls rockdev/boot.img
rockdev/boot.img
```

### II. Development Board Configuration:
```plain
root@ok3568:~# zcat /proc/config.gz  | grep -i bond   //Confirm that bonding has been enabled in the kernel
CONFIG_BONDING=y
root@ok3568:~# vi /etc/netplan/01-netcfg.yaml
```

![Image](https://cdn.nlark.com/yuque/0/2024/png/46863139/1733283509673-fe57af80-4559-42b6-918f-8ac578422c97.png)

```plain
network:
        ethernets:
                eth0:
                        dhcp4: no
                        optional: true
                eth1:
                        dhcp4: no
                        optional: true

        version: 2
        wifis:
mlan0:				//Note the matching network interface name
                        dhcp4: no
                        access-points:		
"test":			//Wi-Fi name
password: "forlinx123456"		//Wi-Fi password
                        optional: true
        bonds:
                bond0:
                        dhcp4: no
addresses: [172.20.2.104/24]		//IP with internet access
gateway4: 172.20.2.254					// Gateway
                        nameservers:
addresses: [223.5.5.5,114.114.114.114]	//DNS server
                        interfaces:
                            - eth0
                            - eth1
                            - mlan0
                        parameters:
mode: balance-alb			//mode7 load balancing
                                mii-monitor-interval: 100
                                lacp-rate: fast
                                transmit-hash-policy: layer2
```

Execute the command to make the configuration take effect.

```plain
root@ok3568:~# netplan apply
```
