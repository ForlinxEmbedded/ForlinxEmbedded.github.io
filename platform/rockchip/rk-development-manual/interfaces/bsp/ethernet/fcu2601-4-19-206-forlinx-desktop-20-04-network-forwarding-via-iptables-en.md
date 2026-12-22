# FCU2601 4.19.206 Forlinx Desktop 20.04 Network Forwarding via iptables

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 16/01/2025 | V1.0 | Initial release |

DISCLAIMER
The copyright of this manual is owned by Forlinx Embedded Technology Co., Ltd. Without the written permission of the Company, no entity or individual has the right to copy, distribute, or reproduce any part of this manual in any form. Violators will be held legally liable.
All services provided by Forlinx Embedded Co., Ltd. are intended to assist users in accelerating the development of their products. Any programs, documents, test results, solutions, support, and other materials and information provided during the service process are for reference only. Users have the right not to use them or to modify them for their own reference. The company does not provide any guarantees regarding completeness, reliability, etc. The company shall not be held liable for any special, incidental, or consequential damages incurred by users during their use for any reason.
General
This method tests the FCU2601 4.19.206 Forlinx Desktop 20.04 R3 version image.

The main implementation is to use the 2601 as a router. Other devices connect to the 2601 device through the network port, and network forwarding can be achieved through iptables, relying on Wi-Fi to connect to the external network.
View Changelog

| **Date**    | **Manual Version**    | **Updates**    |
| --- | --- | --- |
| January 16, 2025    | V1.0    | Filing    |


1. Introduction
1.1 Objectives
Connect multiple devices to the 2601 device's network port, and simultaneously connect to the external network via Wi-Fi.

# 2. Modification Method
## 2.1 Basic IP Configuration
First, in the 2601 terminal, configure the Ethernet and refer to the content below to modify the configuration file /etc/netplan/01-netcfg.yaml.

```plain
network:
        ethernets:
                eth0:
                        addresses: [172.20.2.109/24]
                        #gateway4: 172.20.2.254
                        nameservers:
                                addresses: [114.114.114.114,8.8.8.8]
                eth1:
                        addresses: [172.20.3.109/24]
                        #gateway4: 172.20.3.254
                        nameservers:
                                addresses: [114.114.114.114,8.8.8.8]


        version: 2

```

Comment out the red part of the routing information of the network nodes in the configuration file, and configure the network IP in different network segments.


Secondly, the test is performed on devices connected to the 2601 via an Ethernet port. For example, this method tests the connection of a PC to the 2601 device via an Ethernet port.

The [Routing Information for the Corresponding Network] needs to be configured with the [IP of the 2601 Device Network Port] to which it is connected.

The [IP information] can be set freely, as long as it is in the same subnet as the router information.

The screenshot below shows the eth0 connection and the PC's network configuration during the test:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/ethernet/fcu2601-4-19-206-forlinx-desktop-20-04-network-forwarding-via-iptables-en/1737018390756_998850b8_dc02_41df_9ab1_47e51614b1fe.png)

## 2.2 Implement Network Forwarding Through iptables Configuration
```plain
root@FCU2601:~# iptables -t nat -A POSTROUTING -o mlan0 -j MASQUERADE

root@FCU2601:~# iptables -A FORWARD -i eth0 -o mlan0 -j ACCEPT
root@FCU2601:~# iptables -A FORWARD -i mlan0 -o eth0 -m state --state ESTABLISHED,RELATED -j ACCEPT

root@FCU2601:~# iptables -A FORWARD -i eth1 -o mlan0 -j ACCEPT
root@FCU2601:~# iptables -A FORWARD -i mlan0 -o eth1 -m state --state ESTABLISHED,RELATED -j ACCEPT

```

The first command above adds a rule to the Network Address Translation (NAT) table, allowing multiple hosts in the internal network to share the IP address of the mlan0 node for Internet access while hiding the internal network structure.

The last two sets of commands are the rules for mlan0 to forward to the corresponding nodes. If eth2 and eth3 network cards are used, change the corresponding eth nodes to the corresponding names.

# 3. Verification Method
After completing the above configuration, you can connect to the external network through the device connected to the network port to check whether the network forwarding function is implemented.

# 4. Frequently Asked Questions
When configuring the static IP for Ethernet on 2601, make sure to configure the network IP in a different subnet.

If they are in the same network segment, there will be a situation where only one network port can connect to the external network, while the other network port cannot.
