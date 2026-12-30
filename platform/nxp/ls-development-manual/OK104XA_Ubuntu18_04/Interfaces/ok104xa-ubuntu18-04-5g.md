# OK104xA Ubuntu 18.04 5G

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
| 04/07/2022 | V1.1 | Added the 5G disconnection and reconnection section |
| 11/05/2022 | V1.0 | Initial Version |

## 1. Forwarding 5G Traffic to Ethernet

OK1046A-C2 has a software network configuration `1133_5a59` that supports two SFP ports (`fm1-mac9`, `fm1-mac10`), two RGMII ports (`fm1-mac3`, `fm1-mac4`), and three SGMII ports (`fm1-mac2`, `fm1-mac5`, `fm1-mac6`), for a total of seven Ethernet ports.
The port mapping is as follows:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/Interfaces/ok104xa-ubuntu18-04-5g/1721379376631_c35d5d3b_1a1b_40d3_aa84_99c1b56c8552.webp)

OK1043A-C3 has a software network configuration `1455` that supports one SFP port (`fm1-mac9`), two RGMII ports (`fm1-mac3`, `fm1-mac4`), and four QSGMII ports (`fm1-mac1`, `fm1-mac2`, `fm1-mac5`, `fm1-mac6`), for a total of seven Ethernet ports.

The port mapping is as follows:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/Interfaces/ok104xa-ubuntu18-04-5g/1721379384866_7bfe7478_fdbb_4f13_9923_06c1cc5f9b47.webp)

OK1046A-C3 has a software network configuration `1040_5506` that supports one SFP port (`fm1-mac9`), two RGMII ports (`fm1-mac3`, `fm1-mac4`), and four QSGMII ports (`fm1-mac1`, `fm1-mac5`, `fm1-mac6`, `fm1-mac10`), for a total of seven Ethernet ports.
The port mapping is as follows:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/Interfaces/ok104xa-ubuntu18-04-5g/1721379397900_d22c9433_6a1c_44a2_81a4_bd7c543555d0.webp)

This section uses the OK1046A-C2 development board as an example. OK1046A-C2 currently supports two 5G modules: Quectel RM500Q-GL and Quectel RM500U-CN. Here the Quectel RM500Q-GL 5G module sharing its connection with wired Ethernet is used as an example. After verifying that the 5G module can access the Internet as described in the user manual, configure traffic forwarding as shown below.

## 1.1 Creating a Bridge to Configure LAN Ports

1. Create `/etc/systemd/network/br0.netdev`

```text

[NetDev]
Name=br0
Kind=bridge

```

2. Create `/etc/systemd/network/br0.network`

```text

[Match]
Name=br0
KernelCommandLine=!root=/dev/nfs

[Network]
Address=192.168.3.1/24

```

3. Create the network interface configuration directory

```text

root@localhost:~# touch /etc/systemd/network/fm1-mac2.network
root@localhost:~# touch /etc/systemd/network/fm1-mac4.network
root@localhost:~# touch /etc/systemd/network/fm1-mac5.network
root@localhost:~# touch /etc/systemd/network/fm1-mac6.network
root@localhost:~# touch /etc/systemd/network/fm1-mac9.network
root@localhost:~# touch /etc/systemd/network/fm1-mac10.network

```

Fill in the following content, taking `fm1-mac2.network` as an example:

The `Name=fm1-mac2` property differs and must match the file name.

```text

[Match]
Name=fm1-mac2
KernelCommandLine=!root=/dev/nfs

[Network]
Bridge=br0

```

## 1.2 Enabling 5G Dial-Up at Boot

1. Add 5G auto-start (optional; skip this step if automatic 5G dial-up at boot is not needed)

Append the following content at the end of the `/root/.forlinx` file.

```text

sleep 10     //prevent this service from starting before services it depends on            
/root/Net_Tools/quectel-CM

```

Possible reasons for dial-up failure:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/Interfaces/ok104xa-ubuntu18-04-5g/1733363421366_6da01e56_8620_47bc_afce_38618cdbf276.png)

SIM card inserted upside down, or insufficient SIM card balance

IoT card locked; an APN must be added (`cmnet`: China Mobile; `3gnet`: China Unicom; `ctnet`: China Telecom)

The board has a 4G/5G DIP switch

## 1.3 Installing and Configuring the udhcpd Service

1. Install the udhcpd service

```text

root@localhost:~# apt-get update     //possible reasons for update failure: the board has no network, DNS is not configured, or the RTC clock is not updated
root@localhost:~# apt-get install udhcpd

```

2. Configure the udhcpd service

Open `/etc/udhcpd.conf`

Modify `/etc/udhcpd.conf` to customize the IP pool, gateway, DNS, interface, and so on.

Here the assigned IP range is 192.168.3.20 – 192.168.3.254 and the interface is `br0`

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/Interfaces/ok104xa-ubuntu18-04-5g/1733363396705_800340c0_010d_4c91_ad51_7cf17e98acdf.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK104XA_Ubuntu18_04/Interfaces/ok104xa-ubuntu18-04-5g/1733363448550_8b98a2a0_05f6_4f86_b07e_9b02552a634d.png)

3. Modify `/etc/default/udhcpd` to enable the DHCP service (`yes`).

DHCPD_ENABLED="yes"

4. Check and enable the udhcpd auto-start service

After configuration, start the service: `systemctl start udhcpd.service`

Restart the service: `systemctl restart udhcpd.service`

Enable the service at boot: `systemctl enable udhcpd.service`

Check the service status: `systemctl status udhcpd.service`

## 1.4 Setting Forwarding Rules for the usb0 Interface

1. Set the forwarding rules

```text

root@localhost:~# iptables -t nat -A POSTROUTING -o usb0 -j MASQUERADE(be sure to confirm the -o interface parameter)

```

2. Save the forwarding rules

```text

root@localhost:~# netfilter-persistent save
root@localhost:~# netfilter-persistent reload

```

Reference: [Detailed iptables Guide (CSDN Blog)](https://blog.csdn.net/shiner_chen/article/details/132104300)

`-t nat`: specifies the `nat` table, which is used for Network Address Translation.

`-A POSTROUTING`: `-A` appends a rule to the end of a chain, here the `POSTROUTING` chain. Rules in POSTROUTING are processed just before packets leave a network interface.

`-o usb0`: the `-o` option specifies the output interface; here `usb0` is the designated interface (typically a USB network adapter).

`-j MASQUERADE`: `-j` specifies the target action, here `MASQUERADE`. This enables IP masquerading, replacing the source address with the IP address of the outgoing interface, which is especially useful for dynamically assigned IP addresses.

## 2. Configuring 5G Disconnection and Reconnection

When using 5G, some programs may kill the 5G dial-up script process; in that case, a service is needed to check whether the 5G connection is online in real time. The following describes how to configure 5G reconnection.

## 2.1 Create the `net.sh` script with the following content, save it, and set execute permission.

```text

root@localhost:~# vi ./net.sh 
//script contents
#！/bin/bash
ping -c 2 8.8.8.8
if [ $? -eq 0 ]
then
		echo "net alive" >> net.txt     //net.txt makes it easier to see whether the program has run
currTime=$(date +"%Y-%m-%d %T") >> net.txt    //output the current time
echo $currTime >> net.txt
else
	echo "/root/Net_Tools/quectel-CM &" >> /root/net.txt
	/root/Net_Tools/quectel-CM &
	sleep 30	
fi
//grant execute permission
root@localhost:~# chmod 777 ./net.sh

```

## 2.2 Open `/etc/crontab` and add the content shown in blue

```text

root@localhost:~# vi /etc/crontab
//file contents
# /etc/crontab: system-wide crontab
# Unlike any other crontab you don't have to run the `crontab'
# command to install the new version when you edit this file
# and files in /etc/cron.d. These files also have username fields,
# that none of the other crontabs do.

SHELL=/bin/sh
PATH=/usr/local/sbin:/usr/local/bin:/sbin:/bin:/usr/sbin:/usr/bin

# m h dom mon dow user  command
17 *    * * *   root    cd / && run-parts --report /etc/cron.hourly
25 6    * * *   root    test -x /usr/sbin/anacron || ( cd / && run-parts --report /etc/cron.daily )
47 6    * * 7   root    test -x /usr/sbin/anacron || ( cd / && run-parts --report /etc/cron.weekly )
52 6    1 * *   root    test -x /usr/sbin/anacron || ( cd / && run-parts --report /etc/cron.monthly )
* *     * * *   root    /root/net.sh        
#

```

## 2.3 After adding, reboot the development board; the execution result can be seen in the `/root/net.txt` file.

```text

root@localhost:~# ls
DI  net.sh  Net_Tools  net.txt
root@localhost:~# cat net.txt 
net alive
2018-01-28 15:59:12
/root/Net_Tools/quectel-CM &

```

The `net.txt` file shows that the network is online; if it is offline, the dial-up script is executed again.
