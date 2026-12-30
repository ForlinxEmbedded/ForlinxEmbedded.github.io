# OKA40i Ubuntu WiFi Application Note

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKA40i-C platforms running Forlinx Desktop 16.04. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 21/08/2023 | V1.0 | Initial Version |

## Overview

This document introduces how to use WiFi on the OKA40i-C development board; users can refer to it for operation.

## I. Adding Wi-Fi AP Mode

The Forlinx Desktop 16.04 system on A40i currently does not include Wi-Fi AP functionality and cannot create a hotspot. Install and configure it as follows.

Configure the board's Ethernet port information so the board can access the Internet, then run the following command to install `udhcpd` and `hostapd`:

```text
sudo apt-get update
sudo apt-get install udhcpd
sudo apt-get install hostapd
```

After installation, modify the configuration files to set the IP range assigned by the Wi-Fi hotspot, account and password, etc.

1. First modify `/etc/udhcpd.conf`; the main content is as follows.

```text
start			192.168.10.20		#default: 192.168.0.20
end				192.168.10.254	#default: 192.168.0.254

interface		wlan1			#default: eth0

remaining		yes				#default: yes

#Examles
opt       dns       8.8.8.8 114.114.114.114
option  	subnet  	255.255.255.0
opt       router   	192.168.10.1
opt       wins      192.168.10.1
option  	dns       222.222.222.222 # appened to above DNS servers for a total of 3
option  	domain  	local
option  	lease     864000               # 10 days of seconds
```

The configuration above means: the assigned IP range is 192.168.10.20 to 192.168.10.254, shared through `wlan1`. Save the lease validity time to the `udhcpd` lease file, and configure DNS, gateway, and other information.

2. Modify `/etc/default/udhcpd` and comment out `DHCPD_ENABLED="no"`.

```text
# DHCPD_ENABLED="no"
```

3. Modify `/etc/default/hostapd` to configure the `hostapd.conf` file path.

```text
DAEMON_CONF="/etc/hostapd.conf"
```

4. Add `/etc/hostapd.conf` with the following content:

```text
interface=wlan1
driver=nl80211
ssid=A40i-test
hw_mode=g
channel=6
macaddr_acl=0
auth_algs=1
ignore_broadcast_ssid=0
wpa=2
wpa_passphrase=12345678
wpa_key_mgmt=WPA-PSK
wpa_pairwise=TKIP
rsn_pairwise=CCMP
```

Specify `wlan1`, the Wi-Fi SSID, password, and other information as configured in the example.

5. Add `wifiap.sh`.

```text
#! /bin/bash

echo 1 > /proc/sys/net/ipv4/ip_forward
iptables -t nat -A POSTROUTING -o eth0 -j MASQUERADE
iptables -A FORWARD -i eth0 -o wlan1 -m state --state RELATED,ESTABLISHED -j ACCEPT
iptables -A FORWARD -i wlan1 -o eth0 -j ACCEPT
ifconfig wlan1 192.168.10.1
udhcpd -f /etc/udhcpd.conf &
hostapd -d /etc/hostapd.conf &
```

Enable forwarding with `eth0` as the network source and create an AP through `wlan1`, where `wlan1` is 192.168.10.1.

Set execute permission with `chmod 777 ./wifi.sh`.

6. Test

First make sure `eth0` can access the Internet, for example by obtaining an IP automatically from a router.

Load the Wi-Fi driver.

```text
insmod /lib/modules/3.10.65/8723du.ko
```

Run `wifiap.sh`.

```text
./wifiap.sh
```

Then connect the development board via Wi-Fi from a phone or PC and test Internet access.
