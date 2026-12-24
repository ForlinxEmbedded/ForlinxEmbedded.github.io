# OK3568 4.19.206 Forlinx Desktop 20.04 Configuring Different Subnets on Dual Ethernet Ports

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/12/2026 | V1.0 | Initial release |


## Scope

This document applies primarily to the Forlinx OK3568-C platform running Linux 4.19.206. Other platforms may use it as a reference, but differences exist and customers should adapt the steps to their own systems.

## Configuring Different Subnets on Dual Ethernet Ports

Edit `/etc/netplan/01-netcfg.yaml`:

```text
ethernets:
    eth0:
        addresses: [172.16.0.169/24]
        dhcp4: false
        gateway4: 172.16.0.1
        nameservers:
            addresses: [114.114.114.114,8.8.8.8]
        routes:
              - to: 172.16.0.169
                via: 172.16.0.1
                metric: 100
    eth1:
        addresses: [172.16.2.169/24]
        gateway4: 172.16.2.1
        nameservers:
            addresses: [114.114.114.114,8.8.8.8]
        dhcp4: false
        routes:
              - to: 172.16.2.169
                via: 172.16.2.1
                metric: 100
version: 2
```text
