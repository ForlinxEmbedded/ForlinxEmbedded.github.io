# OK104xA Ubuntu 18.04 Auto-Start at Boot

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
| 04/07/2022 | V1.2 | Added the auto dial-up at boot section. |
| 27/06/2022 | V1.1 | 1. Added automatic login for the root user; <br/>2. Added instructions for using the environment variable configuration file. |
| 11/05/2022 | V1.0 | Initial Version |

## 1. Auto-Start Script

OK104xA provides an auto-start script for configuring applications to start at boot. Script path: `/root/.forlinx.sh`

OK104xA development boards support a user-defined `USER_LED`. Below we write a program to make `USER_LED` blink every two seconds and add it to the auto-start script, so that `USER_LED` blinks after power-on.

## 1.1 Creating the Text File

```text

root@localhost:~# vi led.sh
#!/bin/sh
while true;
do
echo 1 > /sys/class/leds/USER_LED/brightness
sleep 2

echo 0 > /sys/class/leds/USER_LED/brightness
sleep 2
done

```

## 1.2 Granting Execute Permission to the Script

```text

root@localhost:~# chmod 777 led.sh
root@localhost:~# ls -l led.sh
-rwxrwxrwx 1 root root 170 Jan 29 00:02 led.sh

```

## 1.3 Adding the Absolute Path of the Script to the Auto-Start Script

```text

root@localhost:~# vi .forlinx.sh
/root/led.sh                   //add at the last line

```

Save and exit, then reboot the development board. Once the system is up, you will see `USER_LED` blinking every two seconds.

## 2. Automatic Login

The OK104xA serial terminal logs in as `root`, account: `root`, no password. This section describes how to enable automatic root login on the serial port.

Modify the configuration file: `/lib/systemd/system/serial-getty@.service`

Replace the original configuration

```text

ExecStart=-/sbin/agetty -o '-p -- \\u' --keep-baud 115200,38400,9600 %I $TERM

```

with the following:

```text

ExecStart=-/sbin/agetty -a root  --keep-baud 115200,38400,9600 %I $TERM

```

Save and exit, then reboot; the system will automatically log in as `root`.

```text

Ubuntu 18.04.1 LTS localhost ttyS0

localhost login: root (automatic login)

Last login: Sun Jan 28 16:02:02 UTC 2018 on ttyS0
Welcome to Ubuntu 18.04.1 LTS (GNU/Linux 4.14.47 aarch64)

* Documentation:  https://help.ubuntu.com
* Management:     https://landscape.canonical.com
* Support:        https://ubuntu.com/advantage

root@localhost:~#

```

## 3. Using the Environment Variable Configuration File

The OK104xA platform supports importing some environment variables from a file during startup. Taking OK1046A-C3 as an example, you can write the default NIC MAC address in `uEnv.txt` to set a fixed MAC address.

At startup, the system reads the kernel and device tree files from the `boot` directory of the second eMMC partition; if `uEnv.txt` exists, its environment variables are imported. Taking modifying the NIC MAC address as an example: mount path `/run/media/mmcblk0p2/` and create `uEnv.txt`.

```text

root@localhost:~# vi /run/media/mmcblk0p2/boot/uEnv.txt
//add the following content
ethaddr=c2:71:fa:28:ac:4a
eth1addr=56:27:ef:b1:2c:f9
eth2addr=e2:9f:0e:51:2c:70
eth3addr=6e:36:cc:d2:0d:71
eth4addr=1e:67:9a:0e:72:56
eth5addr=32:56:e8:ff:4b:c7
eth6addr=e6:02:7f:60:d1:57

```

Save and exit, then reboot

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/FileSystem/ok104xa-ubuntu18-04-auto-start-at-boot/1721980463897_6d92aca5_ff44_4553_b429_2a8e4f8c39ea.png)

During boot you can see the log message `Importing environment from uEnv.txt ...`

After entering the system, check the NIC MAC address; the environment variable you added has taken effect. In mass production, you can place `uEnv.txt` in the `boot` directory of the flashing USB drive, and it will be automatically flashed into eMMC during flashing.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/FileSystem/ok104xa-ubuntu18-04-auto-start-at-boot/1721980489010_cae20d1a_1e5f_4f1a_a9bd_db5c4035bec4.png)

## 4. Auto Dial-Up at Boot

OK104xA development boards support three 5G modules: Huawei MH5000-31, Quectel RM500Q-GL, and Quectel RM500U-CN. Here the Quectel RM500Q-GL 5G module with a China Mobile 4G SIM card is used as an example. After verifying that the 5G module can access the Internet as described in the user manual, configure auto dial-up at boot as shown below.

## 4.1 Adding the Dial-Up Script Path (in Blue) to the Auto-Start Script

```text

root@localhost:~# vi /root/.forlinx.sh
#!/bin/bash
sleep 5
modprobe iwlwifi
BOARD_NAME=`cat /proc/cmdline | awk -F " " '{print $6}' | awk -F "=" '{print $2}'`
SERDES1=`cat /proc/cmdline | awk -F " " '{print $7}' | awk -F "=" '{print $2}'` 
...
...
...
else
echo "no fmc load !!!" > /var/log/fmc.log   
fi                                                                             
/root/Net_Tools/quectel-CM

```

## 4.2 Saving and Rebooting the Development Board

```text

root@localhost:~# ifconfig usb0
usb0: flags=193<UP,RUNNING,NOARP>  mtu 1500
inet 10.109.218.247  netmask 255.255.255.240
inet6 fe80::50:f4ff:fe00:0  prefixlen 64  scopeid 0x20<link>
ether 02:50:f4:00:00:00  txqueuelen 1000  (Ethernet)
RX packets 3  bytes 920 (920.0 B)
RX errors 0  dropped 0  overruns 0  frame 0
TX packets 7  bytes 1312 (1.3 KB)
TX errors 0  dropped 0 overruns 0  carrier 0  collisions 0

```

## 4.3 Testing Internet Access

```text

root@localhost:~# ping www.baidu.com
PING www.a.shifen.com (39.156.66.18) 56(84) bytes of data.
64 bytes from 39.156.66.18 (39.156.66.18): icmp_seq=2 ttl=51 time=37.7 ms
64 bytes from 39.156.66.18 (39.156.66.18): icmp_seq=3 ttl=51 time=115 ms
64 bytes from 39.156.66.18 (39.156.66.18): icmp_seq=4 ttl=51 time=174 ms
64 bytes from 39.156.66.18 (39.156.66.18): icmp_seq=5 ttl=51 time=49.0 ms
64 bytes from 39.156.66.18 (39.156.66.18): icmp_seq=6 ttl=51 time=47.7 ms
64 bytes from 39.156.66.18 (39.156.66.18): icmp_seq=7 ttl=51 time=125 ms
^C
--- www.a.shifen.com ping statistics ---
7 packets transmitted, 6 received, 14% packet loss, time 6007ms
rtt min/avg/max/mdev = 37.786/91.863/174.894/50.549 ms

```

As shown above, the board dials up automatically after boot and can access the Internet.
