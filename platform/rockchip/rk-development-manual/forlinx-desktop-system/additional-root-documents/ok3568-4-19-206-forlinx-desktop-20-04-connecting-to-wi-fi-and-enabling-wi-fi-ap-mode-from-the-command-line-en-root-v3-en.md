# OK3568 4.19.206 Forlinx Desktop 20.04 Connecting to Wi-Fi from the Command Line (Alternate)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.


## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 08/01/2025 | V1.0 | Initial release |

## Overview

This document describes how to enable Wi-Fi AP mode from the command line.

## 1. Introduction
For scenarios where there is no external display and you need guidance on enabling Wi-Fi AP mode.

## 2. Procedure
### 2.1 Connecting to Wi-Fi from the Command Line
⚠️ **Note: Make sure the Wi-Fi antenna is installed before powering on**

(Wi-Fi SSID: `forlinx-wlan`; Wi-Fi password: `fl03123102650`)

```plain
nmcli --ask dev wifi connect forlinx-wlan password fl03123102650
```

### 2.2 Enabling Wi-Fi AP Mode from the Command Line
First make sure the board can access the Internet, and configure DNS so that external hosts can be pinged

```plain
vi /etc/netplan/01-netcfg.yaml
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-connecting-to-wi-fi-and-enabling-wi-fi-ap-mode-from-the-command-line-en-root-v3-en/d11_img001.webp)

### 2.3 Extract `wifi.zip` from the Annex in the Root Directory
```plain
sudo apt update
sudo apt-get install isc-dhcp-server hostapd rfkill
```

Copy the archive to the board and extract it with `unzip wifi.zip`
Copy `dhcpd.conf` from the extracted `wifi` folder to `/etc/dhcp/`

```plain
sudo cp dhcpd.conf /etc/dhcp/
```

Copy `hostapd.conf` to `/etc/`

```plain
sudo cp hostapd.conf /etc/
```

Copy `wifi.sh` to `/usr/bin/`

```plain
sudo cp wifi.sh /usr/bin/
```

Add executable permissions, then edit the configuration and set `WirelessEnabled=false`,

```plain
sudo chmod 777 /usr/bin/wifi.sh
sudo vi /var/lib/NetworkManager/NetworkManager.state
```

After rebooting, run

```plain
sudo /usr/bin/wifi.sh
```

This enables the Wi-Fi AP
`hostapd.conf` configures the wireless network information (such as the Wi-Fi name and password); `dhcpd.conf` configures dynamic IP assignment for the Wi-Fi AP

## 3. Verification
1. Enable forwarding

```plain
echo 1 > /proc/sys/net/ipv4/ip_forward
```

2. Configure forwarding from `usb0` to the `192.168.0.x` network

```plain
iptables -t nat -A POSTROUTING -s 192.168.0.0/24 -o usb0 -j MASQUERADE
```

3. Allow port forwarding on `eth1`

```plain
iptables -A FORWARD -i eth1 -j ACCEPT
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-connecting-to-wi-fi-and-enabling-wi-fi-ap-mode-from-the-command-line-en-root-v3-en/d11_img002.webp)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-connecting-to-wi-fi-and-enabling-wi-fi-ap-mode-from-the-command-line-en-root-v3-en/d11_img003.webp)

## 4. Annex
[wifi.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2025/zip/45781369/1739933619849-18547701-bb28-4f3e-9dc1-6a839c64ed1e.zip)
