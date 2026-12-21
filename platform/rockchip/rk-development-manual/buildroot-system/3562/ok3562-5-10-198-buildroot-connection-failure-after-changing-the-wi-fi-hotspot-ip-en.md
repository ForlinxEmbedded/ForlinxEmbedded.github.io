# OK3562 5.10.198 Buildroot Connection Failure After Changing the Wi-Fi Hotspot IP

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 08/02/2025 | V1.0 | Initial release |

## Issue Description

After changing the IP address in the `/usr/bin/fltest_hostap.sh` file, the hotspot cannot be connected.

The phone can find the Wi-Fi signal normally, but it shows "Connecting..." or "Obtaining IP address..." and eventually fails to connect or reports an IP configuration error.

Root cause: the Wi-Fi link layer (L2) is up, but IP address allocation by DHCP at the network layer (L3) fails.

The Wi-Fi hotspot function depends on two core components working together:

1. **hostapd**: handles wireless access and authentication (SSID broadcast and password verification).
2. **DHCP service (such as udhcpd)**: distributes IP addresses to clients.

If only `ifconfig wlan0` is used to change the interface address and the DHCP server configuration file is not updated, the DHCP server still tries to assign addresses from the old subnet. The client then gets an incorrect gateway or a conflicting subnet, and the connection cannot be established.

## Solution

First check for conflicting subnets and make sure `wlan0` and the other network interfaces are not on the same subnet.

### 1. Change the Static IP of the Interface

Change the IP address of `wlan0` in the script, for example:

```text
ifconfig wlan0 192.168.0.10 netmask 255.255.255.0
```

### 2. Update the DHCP Configuration File Accordingly

Locate the `/etc/dnsmasq.conf` file and change the `dhcp-range` item to a subnet that matches the new IP:

```text
user=root
listen-address=192.168.2.1
dhcp-range=192.168.2.50,192.168.2.150
server=/114.114.114.114/8.8.8.8
```

### 3. Restart the Services

After the modification, restart the related processes. It is recommended to kill the original processes and then run the startup script again:

```text
killall udhcpd
killall hostapd
# Run the startup script again
/usr/bin/fltest_hostap.sh
```
