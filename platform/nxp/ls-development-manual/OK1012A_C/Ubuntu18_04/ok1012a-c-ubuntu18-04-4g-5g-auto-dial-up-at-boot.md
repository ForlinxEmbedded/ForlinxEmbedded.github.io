# OK1012A-C Ubuntu 18.04 4G/5G Auto Dial-Up at Boot

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Forlinx LS1012 platform. Other platforms may also reference it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 19/03/2024 | V1.0 | Initial Version |

The OK1012A-C platform supports external Forlinx USB-to-5G modules. Currently the Huawei MH500 module and Quectel RM500Q and RM500U modules are supported. This section uses the RM500U module with a China Telecom 5G SIM card as an example; other modules and 4G modules can also refer to it.

Step 1: Open the `/root/.forlinx` file and append the content shown in blue at the end of the file.

```text

root@localhost:~# vi .forlinx.sh
#!/bin/bash
sleep 5
modprobe iwlwifi
BOARD_NAME=`cat /proc/cmdline | awk -F " " '{print $6}' | awk -F "=" '{print $2}'`
SERDES1=`cat /proc/cmdline | awk -F " " '{print $7}' | awk -F "=" '{print $2}'`
...
...
else
echo "no fmc load !!!" > /var/log/fmc.log
fi
/root/Net_Tools/quectel-CM

```

Step 2: Save after adding, and reboot the development board. After reboot, check whether the node has obtained an IP address.

```text

root@localhost:~# ifconfig usb0
usb0: flags=4163<UP,BROADCAST,RUNNING,MULTICAST>  mtu 1500
inet 10.45.38.95  netmask 255.255.255.0  broadcast 10.45.38.255
inet6 fe80::5483:b9ff:fec3:d5f1  prefixlen 64  scopeid 0x20<link>
inet6 240e:440:5200:4302:5483:b9ff:fec3:d5f1  prefixlen 64  scopeid 0x0<global>
ether 56:83:b9:c3:d5:f1  txqueuelen 1000  (Ethernet)
RX packets 6  bytes 2112 (2.1 KB)
RX errors 0  dropped 0  overruns 0  frame 0
TX packets 53  bytes 7839 (7.8 KB)
TX errors 0  dropped 0 overruns 0  carrier 0  collisions 0

```

Step 3: Ping a domain such as Baidu to test Internet access.

```text

root@localhost:~# ping www.baidu.com
PING www.a.shifen.com (110.242.68.4) 56(84) bytes of data.
64 bytes from 110.242.68.4 (110.242.68.4): icmp_seq=1 ttl=53 time=49.4 ms
64 bytes from 110.242.68.4 (110.242.68.4): icmp_seq=2 ttl=53 time=50.8 ms
64 bytes from 110.242.68.4 (110.242.68.4): icmp_seq=3 ttl=53 time=49.7 ms
64 bytes from 110.242.68.4 (110.242.68.4): icmp_seq=4 ttl=53 time=48.2 ms
64 bytes from 110.242.68.4 (110.242.68.4): icmp_seq=5 ttl=53 time=47.2 ms
^C
--- www.a.shifen.com ping statistics ---
5 packets transmitted, 5 received, 0% packet loss, time 4005ms
rtt min/avg/max/mdev = 47.234/49.102/50.823/1.261 ms

```

Verification succeeded; auto dial-up at boot is now enabled.
