# OK3576 6.1.75 Forlinx Desktop 24.04 Using the 5 GHz Band for Wi-Fi AP Mode

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/03/2026 | V1.0 | Initial release |


## Overview

Using the 5 GHz band for Wi-Fi AP mode on OK3576 6.1.75 Forlinx Desktop 24.04.

## Script

```text
#!/bin/bash

#  It is necessary to ensure that the STA nodes of the WiFi have been deactivated.
#  It is necessary to ensure that the STA nodes of the WiFi have been deactivated.
#  It is necessary to ensure that the STA nodes of the WiFi have been deactivated.

nmcli connection delete "OK3576-test-AP"

iptables -t nat -A POSTROUTING -o eth0 -j MASQUERADE

if ! iptables -t nat -C POSTROUTING -o eth0 -j MASQUERADE 2>/dev/null; then
    echo "Chain 'MASQUERADE' does not exist. Switching iptables version..."
    update-alternatives --set iptables /usr/sbin/iptables-legacy
    iptables -t nat -A POSTROUTING -o eth0 -j MASQUERADE
fi

sysctl net.ipv4.ip_forward=1

# Create the AP connection
nmcli con add type wifi ifname wlan0 con-name OK3576-test-AP autoconnect yes ssid OK3576_WIFI_AP

nmcli c modify OK3576-test-AP 802-11-wireless.mode ap
nmcli c modify OK3576-test-AP 802-11-wireless.band a
nmcli c modify OK3576-test-AP 802-11-wireless.channel 36
nmcli c modify OK3576-test-AP 802-11-wireless.powersave 2
nmcli c modify OK3576-test-AP ipv4.method shared

# Security settings
nmcli connection modify OK3576-test-AP wifi-sec.key-mgmt wpa-psk
nmcli connection modify OK3576-test-AP wifi-sec.psk 12345678
nmcli connection modify OK3576-test-AP wifi-sec.pmf disable

# Bring up the connection
nmcli con up OK3576-test-AP
```text
