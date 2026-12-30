# OK104xA Ubuntu 18.04 VLAN Configuration

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the LS1043 and LS1046 platforms running Ubuntu 18.04. Other platforms may also reference it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 08/04/2026 | V1.0 | Initial Version |

## 1. Concepts

Core concept of VLAN (Virtual Local Area Network): multiple "virtual" mini-switches created on one physical switch. Each mini-switch (i.e., each VLAN) is an independent broadcast domain, and traffic between them is isolated at Layer 2 (Data Link Layer), just as if they were connected to different physical switches.

The key to implementing this is adding a 4-byte **VLAN Tag** to a standard Ethernet frame, which contains a 12-bit **VLAN ID** identifying which VLAN the frame belongs to. VLAN-capable devices use this ID to distinguish and process traffic from different VLANs.

## 2. Procedure

## Creating the Virtual VLAN Interface

This file is used to create a virtual VLAN network device at system startup. Here `Name=vlan100` is the name of the VLAN interface and `Id=100` is the VLAN ID.

```text

root@localhost:~# vi /etc/systemd/network/vlan100.netdev
[NetDev]
Name=vlan100
Kind=vlan

[VLAN]
Id=100

```

## Configuring the IP Address of the VLAN Interface

This file assigns an IP address to the VLAN device created above and activates it. If this VLAN needs to access external networks, you can configure a gateway, for example `Gateway=192.168.0.1`.

```text

root@localhost:~# vi /etc/systemd/network/vlan100.network
[Match]
Name=vlan100

[Network]
Address=192.168.0.70/24

```

## Configuring the Parent Interface

To allow VLAN traffic to pass through the physical NIC, ensure the parent interface (here `fm1-mac3`) is active but has no IP address assigned (unless it has a native VLAN IP). This step is important: it tells the systemd-networkd service that `fm1-mac3` mainly serves as the carrier for VLAN `vlan100`.

```text

root@localhost:~# vi /etc/systemd/network/fm1-mac3.network
[Match]
Name=fm1-mac3

[Network]
VLAN=vlan100
# Important: do not assign an IP address; declare this interface as a VLAN carrier
# If this physical interface needs to carry multiple VLANs in your topology, you can write:VLAN=vlan100,vlan200

```

## Applying the Configuration

After creating the configuration files, restart the `systemd-networkd` service to apply them.

```text

root@localhost:~# systemctl restart systemd-networkd

```

## 3. Practical Verification

## Configuration Declaration

VLAN configuration information of development board 1

![](https://cdn.nlark.com/yuque/0/2026/png/43856062/1770008917419-82cfd039-580d-423f-8af7-e1541d96974a.png)

VLAN configuration information of development board 2

![](https://cdn.nlark.com/yuque/0/2026/png/43856062/1770009098993-dcd24327-5d56-4c59-b111-270a7e238599.png)

![](https://cdn.nlark.com/yuque/0/2026/png/43856062/1770009349842-3ca57b8f-c968-43a7-a624-df496bc61e67.png)

## Testing with the Same VLAN ID

Now connect the two interfaces `192.168.0.78` and `192.168.0.70`, both with VLAN ID 100, directly with a network cable and test with `ping`:

![](https://cdn.nlark.com/yuque/0/2026/png/43856062/1770009725448-e20015aa-6581-4841-ae72-e0dc990028c7.png)

![](https://cdn.nlark.com/yuque/0/2026/png/43856062/1770009739446-c246ea25-7623-4ce8-92c4-8697286e1b29.png)

## Testing with Different VLAN IDs

![](https://cdn.nlark.com/yuque/0/2026/png/43856062/1770010043015-ca712cc0-51e4-4a15-9dc1-64d7eec41503.png)

![](https://cdn.nlark.com/yuque/0/2026/png/43856062/1770010054251-8cc46d89-4e50-49e7-8bad-234df2e52678.png)

As can be seen, even with IP addresses in the same subnet, a different VLAN ID prevents a response.

In summary, to test the VLAN function you need to create a virtual VLAN interface attached to an actual physical interface; that physical interface can carry multiple VLAN interfaces. Then configure different IDs according to your needs to verify VLAN functionality.

## 4. Capturing Packets to Inspect the VLAN Tag

When two interfaces with the same VLAN ID respond to each other, you can also capture packets with `tcpdump` to see frames carrying a VLAN tag, as shown below

![](https://cdn.nlark.com/yuque/0/2026/png/43856062/1770013364118-7aa98fb6-c6f1-47df-8e46-7b3d5fc1f31c.png)

## VLAN Identifier

The prominent `vlan 100` on each line clearly indicates that the packet belongs to the virtual LAN with VLAN ID 100.

## 802.1Q Tag

`ethertype 802.1Q (0x8100)` on each line indicates that the Ethernet frame uses the **802.1Q protocol**, the IEEE standard for VLAN tagging. The hexadecimal value `0x8100` is the TPID embedded in the Ethernet frame header, telling network devices "this frame carries a VLAN tag".

## 5. Setting the VLAN ID on a PC

You can also set a VLAN ID on a Windows PC to test against the development board.

![](https://cdn.nlark.com/yuque/0/2026/png/43856062/1770014958068-07bbd75e-b945-4670-a800-bfe821190079.png)

![](https://cdn.nlark.com/yuque/0/2026/png/43856062/1770014986189-9a69d03d-53ad-4992-84a1-12e6a70bf612.png)![](https://cdn.nlark.com/yuque/0/2026/png/43856062/1770015047913-23e8c520-f3ee-49aa-bcd2-ae47b8ade74c.png)

![](https://cdn.nlark.com/yuque/0/2026/png/43856062/1770015123682-2c07049e-58c3-4d47-8850-a23b697f94c7.png)
