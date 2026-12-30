# OK1028A-C Ubuntu 18.04 Wi-Fi Interface

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Forlinx **OK1028A-C** platform. Other platforms may also reference it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 31/03/2023 | V1.0 | Initial Version |

## 1. Optimizing Wi-Fi Functionality

## 1.1 Overview

The OK1028A-C platform has an onboard M.2 PCIe interface supporting Intel 3168NGW and RTL8822CE devices. However, in Wi-Fi AP mode, the first connection attempt may fail or report a wrong password, mainly due to Wi-Fi protocol incompatibility and insufficient entropy.

## 1.2 Modification Procedure

### 1.2.1 Modifying the Wi-Fi Configuration

Open the Wi-Fi configuration file:

File path: `/etc/hostapd/hostapd.conf`

```text

interface=wlP1p1s0
driver=nl80211
ssid=wifi_test
channel=9
hw_mode=g
macaddr_acl=0
ignore_broadcast_ssid=0
auth_algs=1
wpa=2  //modify this option
wpa_passphrase=12345678
wpa_key_mgmt=WPA-PSK
wpa_pairwise=TKIP
rsn_pairwise=CCMP

```

`wpa=1` selects WPA encryption, `2` selects WPA2, and `3` enables WPA/WPA2 compatibility

### 1.2.2 Increasing Entropy

Entropy measures the strength of randomness. It is used for encryption and pseudo-random number generation to maximize the randomness of the random number pool. Entropy is also used for login credentials such as user passwords to make them unpredictable.

Therefore, insufficient entropy can cause "wrong password" errors. The system can increase entropy through operations such as key presses, but right after boot this is often insufficient. The following describes how to increase entropy.

Ensure the development board has Internet access, then install the `haveged` service.

```text

# apt-get install haveged
# vi /lib/systemd/system/haveged.service
[Unit]
Description=Entropy daemon using the HAVEGE algorithm
Documentation=man:haveged(8) http://www.issihosts.com/haveged/
DefaultDependencies=no
ConditionVirtualization=!container
After=apparmor.service systemd-random-seed.service systemd-tmpfiles-setup.service
Before=sysinit.target shutdown.target

[Service]
EnvironmentFile=-/etc/default/haveged
ExecStart=/usr/sbin/haveged -F -d 32 --verbose=1  //modify this line
#ExecStart=/usr/sbin/haveged --Foreground --verbose=1 $DAEMON_ARGS
SuccessExitStatus=143
SecureBits=noroot-locked
NoNewPrivileges=yes
CapabilityBoundingSet=CAP_SYS_ADMIN
PrivateTmp=yes
PrivateDevices=yes
PrivateNetwork=yes
ProtectSystem=full
ProtectHome=yes

[Install]
WantedBy=default.target

# systemctl enable /lib/systemd/system/haveged.service  //enable the service to start at boot
# reboot    //reboot the development board
...
...
...
# cat /proc/sys/kernel/random/entropy_avail     //check the result
2059

```

Afterwards, connecting to Wi-Fi will no longer produce wrong-password or connection-timeout errors.
