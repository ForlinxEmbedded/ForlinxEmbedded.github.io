# OK3588 5.10.209 Forlinx Desktop 22.04 Setting Up a Network Bridge

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 30/08/2025 | V1.0 | Initial release |


## Overview

Create a network bridge on Forlinx Desktop 22.04.

## 1. Creating a Network Bridge

### 1.1 Manual Creation

1. Create a bridge device named `br0` (the name is customizable):

```text
sudo ip link add name br0 type bridge
```text
2. Add physical or virtual network interfaces (for example, `lan1`, `lan2`) to the bridge:

```text
sudo ip link set lan1 master br0
sudo ip link set lan2 master br0
....
```text
3. Bring up the bridge and interfaces:

```text
sudo ip link set br0 up
sudo ip link set lan1 up
sudo ip link set lan2 up
....
```text
4. (Optional) Assign an IP address to the bridge:

```text
sudo ip addr add 192.168.1.100/24 dev br0
```text
5. (Optional) Configure a default route if the bridge needs external network access:

```text
sudo ip route add default via 192.168.1.1
```text
6. Check the bridge status:

```text
ip link show type bridge
bridge link
```text
### 1.2 Configuration File (Automatic Creation)

Create `/etc/netplan/01-NM-netcfg.yaml` with the following content:

```text
network:
    version: 2
    renderer: NetworkManager
    ethernets:
    lan1:
        dhcp4: no
    lan2:
        dhcp4: no
    bridges:
    br0:
        interfaces:
            - lan1
            - lan2
    addresses:
        - 192.168.1.100/24
```text
The example above creates a bridge named `br0` with `lan1` and `lan2` and address `192.168.1.100`. Add a gateway if external network access is required.

> **Note:** YAML syntax is strict; see [https://www.runoob.com/w3cnote/yaml-intro.html](https://www.runoob.com/w3cnote/yaml-intro.html).

## 2. Verification

If the bridge is `br0` with interfaces `lan0` and `lan1`, those interfaces have no IP of their own; assign the IP to `br0` instead.

For two devices under the same bridge with IP addresses in the same subnet, ping between them to verify connectivity.
