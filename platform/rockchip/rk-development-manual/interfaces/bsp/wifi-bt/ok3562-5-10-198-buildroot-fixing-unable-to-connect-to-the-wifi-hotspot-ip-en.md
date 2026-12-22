# OK3562 5.10.198 Buildroot Fixing Unable to Connect to the WiFi Hotspot IP

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 08/02/2025 | V1.0 | Initial release |

## Overview

After modifying the WiFi IP, a phone cannot connect to the hotspot.

# **Issue Description**
<font style="color:#000000;">After changing the IP in /usr/bin/fltest_hostap.sh, connection fails.</font>

<font style="color:#000000;">The phone can find the WiFi signal normally, but displays "Connecting..." or "Obtaining IP address..." and eventually fails to connect or reports an IP configuration error.</font>

<font style="color:#000000;">Root cause: the WiFi link layer (L2) is up, but DHCP address assignment at the network layer (L3) fails.</font>

<font style="color:#000000;">The WiFi hotspot function relies on the cooperation of two core components:</font>

<font style="color:#000000;">1. </font><font style="color:#000000;">hostapd</font><font style="color:#000000;">: </font><font style="color:#000000;">handles wireless access, authentication (</font><font style="color:#000000;">SSID </font><font style="color:#000000;">broadcast and password verification). </font>

<font style="color:#000000;">2. </font><font style="color:#000000;">DHCP service (such as udhcpd):</font><font style="color:#000000;"> distributes IP addresses to clients.</font>

<font style="color:#000000;">If only ifconfig wlan0 was used to change the interface address without updating the DHCP server configuration file, the DHCP server will still try to assign IPs from the old subnet, causing an incorrect client gateway or subnet conflict and preventing the connection.</font>

# **Solution**
<font style="color:#000000;">First check for conflicting subnets and make sure wlan0 and other network interfaces are not in the same subnet.</font>

<font style="color:#000000;">1. Change the static IP of the network interface</font>

<font style="color:#000000;">Change the IP address of wlan0 in the script, for example:</font>

```plain
ifconfig wlan0 192.168.0.10 netmask 255.255.255.0
```

2. Update the DHCP configuration file accordingly

<font style="color:rgb(51,51,51);">Locate </font><font style="color:rgb(231,76,60);">/etc/dnsmasq.conf</font><font style="color:rgb(51,51,51);"> and modify the dhcp-range entry to a subnet matching the new IP:</font>

```plain
user=root
listen-address=192.168.2.1
dhcp-range=192.168.2.50,192.168.2.150
server=/114.114.114.114/8.8.8.8
```

3. Restart the services

After the changes, the relevant processes must be restarted. It is recommended to kill the existing processes before running the startup script:

```plain
killall udhcpd
killall hostapd
# Re-run the startup script
/usr/bin/fltest_hostap.sh
```
