# OK3588 Ubuntu 20.04 Enabling WiFi 6

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 21/01/2025 | V1.0 | Initial release |

## Overview

This article describes the applicable platform and material version, and the goal of enabling WiFi 6 on OK3588 Ubuntu 20.04.

## 1. Background

When using the `fltest_hostapd.sh` script on OK3588 with the aw-xm458 module to start an AP, the default is WiFi 4; the script can be modified to enable WiFi 5.

To enable WiFi 6, the hostapd version must be changed; the built-in hostapd (v2.9) does not support WiFi 6.

Adapted system: Ubuntu 20.04 R5

## 2. Obtaining the Source Code

```shell
root@ok3588:# git clone git://w1.fi/srv/git/hostap.git
```

## 3. Adaptation Procedure

1. Remove the built-in `hostapd` and install the required dependencies.
2. Obtain the latest `hostapd` source code, then build and install it.
3. Modify Forlinx's AP script and WiFi configuration file.

### 3.1 Removing the Built-in hostapd and Installing Dependencies

```shell
sudo apt-get update
sudo apt remove hostapd
sudo apt-get install libnl-3-dev libnl-genl-3-dev
sudo apt-get install libssl-dev
```

### 3.2 Downloading and Building the Latest hostapd

```shell
root@ok3588:# git clone git://w1.fi/srv/git/hostap.git
root@ok3588:# cd hostap/hostapd/
```

Running `make` directly reports that a configuration file is required:

```shell
root@ok3588:/hostap/hostapd# make
Building hostapd requires a configuration file
(.config). See README for more instructions. You can
run "cp defconfig .config" to create an example
configuration.
make: *** [../src/build.rules:45: verify_config] Error 1

root@ok3588:/hostap/hostapd# vi defconfig
```

Edit `defconfig` and uncomment `CONFIG_IEEE80211AX=y` and `CONFIG_IEEE80211AC=y` by removing the leading `#`:

```shell
# IEEE 802.11ac (Very High Throughput) support
CONFIG_IEEE80211AC=y

# IEEE 802.11ax HE support
CONFIG_IEEE80211AX=y
```

Locate the libnl path:

```shell
root@ok3588:/hostap/hostapd# find / -name "*libnl*"
```

Also update the `LIBS` and `CFLAGS` paths in `defconfig` if needed:

```shell
#LIBS += -L/usr/lib
#CFLAGS += -I/usr/include
```

After editing, do not forget to run `cp defconfig .config` before running `make`:

```shell
root@ok3588:/hostap/hostapd# cp defconfig .config
root@ok3588:/hostap/hostapd# make
```

After `make` succeeds, install `hostapd`:

```shell
root@ok3588:/hostap/hostapd# make install
install -D hostapd /usr/local/bin//hostapd
install -D hostapd_cli /usr/local/bin//hostapd_cli
```

Check the `hostapd` version and installation path:

```shell
root@ok3588:/hostap/hostapd# /usr/local/bin//hostapd -v
hostapd v2.12-devel-hostap_2_11-526-gc78295c35+
User space daemon for IEEE 802.11 AP management,
IEEE 802.1X/WPA/WPA2/EAP/RADIUS Authenticator
Copyright (c) 2002-2024, Jouni Malinen <j@w1.fi> and contributors
```

### 3.3 Modifying the Forlinx AP Script and WiFi Configuration File

Edit `/usr/bin/fltest_hostapd.sh`:

```shell
vi /usr/bin/fltest_hostapd.sh
```

```shell
#!/bin/sh

cnt=`ps aux | grep wpa_supplicant | grep -v grep  | wc -l`
if [ "${cnt}" != "0" ];then
        killall wpa_supplicant > /dev/null
fi

cnt1=`ps aux | grep hostapd | grep -v grep  | wc -l`
if [ "${cnt1}" != "0" ];then
        killall hostapd > /dev/null
fi

/etc/init.d/dnsmasq stop

echo 1 > /proc/sys/net/ipv4/ip_forward
iptables -t nat -A POSTROUTING -o eth0 -j MASQUERADE

sleep 1
ifconfig uap0 192.168.2.1

#hostapd /etc/hostapd-2.4g.conf &                # Modify this line
/usr/local/bin/hostapd /etc/hostapd-5g.conf &  		# Modify this line
/etc/init.d/dnsmasq start
```

Modify the configuration file:

```shell
root@ok3588:/hostap/hostapd# cat /etc/hostapd-5g.conf
interface=uap0
driver=nl80211
ssid=OK3588_WIFI_5G_AP
wpa_passphrase=12345678

country_code=US

wpa=2
wpa_key_mgmt=WPA-PSK
rsn_pairwise=CCMP

hw_mode=a
ieee80211n=1
ht_capab=[HT40+][LDPC][SHORT-GI-20][SHORT-GI-40][TX-STBC][RX-STBC1][DSSS_CCK-40]
vht_oper_chwidth=1
vht_oper_centr_freq_seg0_idx=42
ieee80211ac=1

ieee80211ax=1    # Add this line
channel=36
```

## 4. Testing

Finally, run the `fltest_hostapd` command to test.
