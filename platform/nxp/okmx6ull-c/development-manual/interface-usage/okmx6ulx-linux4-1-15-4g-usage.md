# OKMX6ULx Linux 4.1.15 4G Module Usage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Linux 4.1.15 operating system on the Forlinx OKMX6ULL platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/02/2022 | V1.0 | Initial Version |

## Overview

This document describes how to use the 4G module on the OKMX6ULL-S development board. Users can follow this document to perform the operations.

## 1. PPP Dial-Up with the EC20

Dial-up method:

```text
root@fl-imx6ull:/#  pppd call quectel-ppp &
[1] 669
root@fl-imx6ull:/# pppd options in effect:
debug           # (from /etc/ppp/peers/quectel-ppp)
nodetach                # (from /etc/ppp/peers/quectel-ppp)
dump            # (from /etc/ppp/peers/quectel-ppp)
noauth          # (from /etc/ppp/peers/quectel-ppp)
user test               # (from /etc/ppp/peers/quectel-ppp)
password ??????         # (from /etc/ppp/peers/quectel-ppp)
remotename 3gppp                # (from /etc/ppp/peers/quectel-ppp)
/dev/ttyUSB3            # (from /etc/ppp/peers/quectel-ppp)
115200          # (from /etc/ppp/peers/quectel-ppp)
lock            # (from /etc/ppp/peers/quectel-ppp)
connect chat -s -v -f /etc/ppp/peers/quectel-chat-connect               # (from /etc/ppp/peers/quectel-ppp)
disconnect chat -s -v -f /etc/ppp/peers/quectel-chat-disconnect         # (from /etc/ppp/peers/quectel-ppp)
nocrtscts               # (from /etc/ppp/peers/quectel-ppp)
modem           # (from /etc/ppp/peers/quectel-ppp)
hide-password           # (from /etc/ppp/peers/quectel-ppp)
novj            # (from /etc/ppp/peers/quectel-ppp)
novjccomp               # (from /etc/ppp/peers/quectel-ppp)
ipcp-accept-local               # (from /etc/ppp/peers/quectel-ppp)
ipcp-accept-remote              # (from /etc/ppp/peers/quectel-ppp)
ipparam 3gppp           # (from /etc/ppp/peers/quectel-ppp)
noipdefault             # (from /etc/ppp/peers/quectel-ppp)
ipcp-max-failure 30             # (from /etc/ppp/peers/quectel-ppp)
defaultroute            # (from /etc/ppp/peers/quectel-ppp)
usepeerdns              # (from /etc/ppp/peers/quectel-ppp)
noccp           # (from /etc/ppp/peers/quectel-ppp)
abort on (BUSY)
abort on (NO CARRIER)
abort on (NO DIALTONE)
abort on (ERROR)
abort on (NO ANSWER)
timeout set to 30 seconds
send (AT^M)
expect (OK)
^M OK
got it

send (ATE0^M)
expect (OK)
^M
^M
OK
got it

send (ATI;+CSUB;+CSQ;+CPIN?;+COPS?;+CGREG?;&D2^M)
expect (OK)
^M
^M
Quectel^M
EC20F^M
Revision: EC20CEHCR06A02M1G^M
^M
SubEdition: V03^M
^M
+CSQ: 15,99^M
^M
+CPIN: READY^M
^M
+COPS: 0,0,"CHN-CT",7^M
^M
+CGREG: 0,1^M
^M
OK
got it

send (AT+CGDCONT=1,"IP","ctnet",,0,0^M)
expect (OK)
^M
^M
OK
got it

send (ATD*99#^M)
expect (CONNECT)
^M
^M
CONNECT
got it

Script chat -s -v -f /etc/ppp/peers/quectel-chat-connect finished (pid 670), status = 0x0
Serial connection established.
using channel 2
Using interface ppp0
Connect: ppp0 <--> /dev/ttyUSB3
sent [LCP ConfReq id=0x1 <asyncmap 0x0> <magic 0x46c036e0> <pcomp> <accomp>]
rcvd [LCP ConfReq id=0x2 <asyncmap 0x0> <auth chap MD5> <magic 0x80f83358> <pcomp> <accomp>]
sent [LCP ConfAck id=0x2 <asyncmap 0x0> <auth chap MD5> <magic 0x80f83358> <pcomp> <accomp>]
rcvd [LCP ConfAck id=0x1 <asyncmap 0x0> <magic 0x46c036e0> <pcomp> <accomp>]
rcvd [LCP DiscReq id=0x3 magic=0x80f83358]
rcvd [CHAP Challenge id=0x1 <7ca489f16381d3846860e3347e9d9430>, name = "UMTS_CHAP_SRVR"]
sent [CHAP Response id=0x1 <a1ba35e87481d15cfacad44b680d2712>, name = "test"]
rcvd [CHAP Success id=0x1 ""]
CHAP authentication succeeded
CHAP authentication succeeded
sent [IPCP ConfReq id=0x1 <addr 0.0.0.0> <ms-dns1 0.0.0.0> <ms-dns2 0.0.0.0>]
rcvd [IPCP ConfReq id=0x2]
sent [IPCP ConfNak id=0x2 <addr 0.0.0.0>]
rcvd [IPCP ConfNak id=0x1 <addr 172.20.74.101> <ms-dns1 222.222.222.222> <ms-dns2 222.222.202.202>]
sent [IPCP ConfReq id=0x2 <addr 172.20.74.101> <ms-dns1 222.222.222.222> <ms-dns2 222.222.202.202>]
rcvd [IPCP ConfReq id=0x3]
sent [IPCP ConfAck id=0x3]
rcvd [IPCP ConfAck id=0x2 <addr 172.20.74.101> <ms-dns1 222.222.222.222> <ms-dns2 222.222.202.202>]
Could not determine remote IP address: defaulting to 10.64.64.64
local  IP address 172.20.74.101
remote IP address 10.64.64.64
primary   DNS address 222.222.222.222
secondary DNS address 222.222.202.202
Script /etc/ppp/ip-up started (pid 678)
Script /etc/ppp/ip-up finished (pid 678), status = 0x0

root@fl-imx6ull:/# ifconfig ppp0
ppp0      Link encap:Point-to-Point Protocol
inet addr:172.20.74.101  P-t-P:10.64.64.64  Mask:255.255.255.255
UP POINTOPOINT RUNNING NOARP MULTICAST  MTU:1500  Metric:1
RX packets:4 errors:0 dropped:0 overruns:0 frame:0
TX packets:4 errors:0 dropped:0 overruns:0 carrier:0
collisions:0 txqueuelen:3
RX bytes:52 (52.0 B)  TX bytes:58 (58.0 B)

root@fl-imx6ull:/# cat /etc/resolv.conf
nameserver 222.222.222.222
nameserver 222.222.202.202
root@fl-imx6ull:/# route -n
Kernel IP routing table
Destination     Gateway         Genmask         Flags Metric Ref    Use Iface
0.0.0.0         0.0.0.0         0.0.0.0         U     0      0        0 ppp0
10.64.64.64     0.0.0.0         255.255.255.255 UH    0      0        0 ppp0
```

+ Network connectivity test:

```text
root@imx6ulevk:/# ping www.baidu.com  -c 3 -I ppp0
PING www.baidu.com (220.181.38.149): 56 data bytes
64 bytes from 220.181.38.149: seq=0 ttl=52 time=111.762 ms
64 bytes from 220.181.38.149: seq=1 ttl=52 time=121.953 ms
64 bytes from 220.181.38.149: seq=2 ttl=52 time=86.233 ms

--- www.baidu.com ping statistics ---
3 packets transmitted, 3 packets received, 0% packet loss
round-trip min/avg/max = 86.233/106.649/121.953 ms
```

+ Dial-up with `quectel-pppd.sh`

The command format is as follows:

`./quectel-pppd.sh <serial device name (e.g. /dev/ttyUSB3)> <APN> <username> <password>`

`ip-up`: after `pppd` obtains the IP address and DNS, it automatically calls this script to configure the system DNS.

+ Hang up the connection:

`quectel-ppp-kill` is used to hang up the dial-up connection. `pppd` must be hung up properly; otherwise the next PPP dial-up may fail.

Run `quectel-ppp-kill`.

## 2. Using a Private Network SIM Card

**I. Notes for Quectel standard 4G modules when using a private network:**

1. Quectel modules leave the APN / username / password empty by default.
2. A private network SIM card requires the APN, username, and password provided by the carrier. There are two ways to configure them:
3. Configure via AT commands provided by Quectel. This is reliable, and you can query the settings again with AT commands to confirm.
4. Configure via the Windows network adapter properties UI. This is highly integrated and needs no third-party tool, but if the module has not registered on the network, the configuration UI may be inaccessible or cannot be found, so it is difficult to guarantee whether the configuration takes effect.

For the reasons above, the recommended APN configuration procedure is as follows:

A. Use AT commands to set the username and password, then query them with AT commands to confirm. See Chapter 2 below for details.

B. To prevent the Windows UI configuration from overwriting the AT command settings, after the AT command settings succeed, set the APN / username / password in the Windows network adapter UI to the same values before establishing a data connection in Windows.

1. Signal strength in banks is generally poor and the module often switches between 2G and 3G networks, causing an unstable connection. It is recommended to lock the module to a stable network during testing.

Note: After executing the fixed-network command, whenever the location changes or the SIM card is replaced, restore automatic network selection before configuring again.

II. **AT Commands and Tools**

1. Setting the APN, username, and password

`AT+QCFG="cdmaruim",1` ----------- Required only for China Telecom private network SIM cards; harmless for other cards

`AT+QCTPWDCFG="<username>","<password>"` ------- Required only for China Telecom private network SIM cards; harmless for other cards

`AT+QICSGP=1,1,"<APN>","<username>","<password>"` ----------- Required for all carrier private network SIM cards; sets the APN, username, and password

(Set the APN, username, and password above according to your SIM card.)

+ China Telecom SIM card:

The following is a local AT command log; note the APN and user in the log:

```text
[2017-12-25_11:43:37]AT+QCFG="cdmaruim",1
[2017-12-25_11:43:37]OK
[2017-12-25_11:44:05]AT+QCTPWDCFG="test_username","test_password"
[2017-12-25_11:44:05]OK
[2017-12-25_11:44:36]AT+QICSGP=1,1,"test_apn","test_username","test_password"
 [2017-12-25_11:44:36]OK
[2017-12-25_11:44:45]AT+QCTPWDCFG?
[2017-12-25_11:44:45]+QCTPWDCFG: "test_username","test_password"
[2017-12-25_11:44:45]OK
[2017-12-25_11:44:50]AT+QICSGP=1
[2017-12-25_11:44:50]+QICSGP: 1,"test_apn","test_username","test_password",X
[2017-12-25_11:44:50]OK
```

+ China Mobile / China Unicom SIM cards:

The following is a local AT command log; note the APN and user in the log:

```text
[2017-12-25_11:44:36]AT+QICSGP=1,1,"test_apn","test_username","test_password"
[2017-12-25_11:44:36]OK
[2017-12-25_11:44:45]AT+QCTPWDCFG?
[2017-12-25_11:44:45]+QCTPWDCFG: "test_username","test_password"
[2017-12-25_11:44:45]OK
[2017-12-25_11:44:50]AT+QICSGP=1
[2017-12-25_11:44:50]+QICSGP: 1,"test_apn","test_username","test_password",X
[2017-12-25_11:44:50]OK
```

The network adapter UI properties are configured as follows:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-4g-usage/1722042174991_4b73c9b0_291a_417b_a648_fb080d796dd2.png)

Note: If no SIM card is inserted, or the module fails to register on the network after inserting a SIM card, this properties UI may not be visible in the system.

2. Setup tool: Qcom

> Confirm that the module driver is installed. After successful installation, the following COM ports are shown in Device Manager on the PC:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-4g-usage/1722042175177_89da90a6_b8d7_4973_8418_e53d2b6ec320.png)

`Quectel USB AT Port` is the port used to send the AT commands above.

Qcom is a portable tool; double-click `QCOM_V1.6.exe` to open it.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-4g-usage/1722042175595_bf36f042_9ad1_47cc_a051_61391fd08289.png)

1. Select the port corresponding to `Quectel USB AT Port`;
2. Open the serial port;
3. Enter the three AT commands in the box on the right (use English input including punctuation);
4. Check the second small box on the right, then click the numbered button to send the command;
5. Restart the PC after the settings succeed;
6. **Lock the network mode**

`AT+QCFG="nwscanmode"` ---- queries the current network mode;

`AT+QCFG="nwscanmode",3` ---- parameter `3` locks the module to the 4G network; see the AT command manual for details

## 3. Fixing the Virtual Serial Ports of the 4G Module

Run `udevadm info -a -p /sys/bus/usb-serial/devices/ttyUSB0` to view the attributes of each device

As shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-4g-usage/1722042495587_63a35f8d_3514_49ef_96f1_fade2bf3e044.png)

Take the two identifiers in the highlighted boxes above as the flags for recognizing the virtual serial ports.

Create a new rule file: `touch /etc/udev/rules.d/r-imx6ul-usb.rules`

Write the rule into the rule file

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-4g-usage/1722042495835_2daf948e_4dd5_42f6_9d46_2ab62ba61c01.png)

Save and exit

Run `reboot` to restart

You can see the new link points

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-4g-usage/1722042496039_4f7f5b5f_7568_4f8f_8509_3a797b133f27.png)

## 4. Sharing 4G Data with a WiFi AP

## 1. 4G Dial-Up

If the 4G module is an EC20, use the following command to dial up:

```text
root@fl-imx6ull:~# quectel-CM  &
```

If the 4G module is an EC200N, use the following command to dial up:

```text
root@fl-imx6ull:~# fltest_4gCat1.sh  &
```

## 2. Configuring Forwarding

```text
root@fl-imx6ull:~# echo 1 > /proc/sys/net/ipv4/ip_forward
root@fl-imx6ull:~# iptables -t nat -A POSTROUTING -o eth2 -j MASQUERADE
```

## 3. Configuring the WiFi Mode and IP

```text
root@fl-imx6ull:~# ifconfig wlan0 up
root@fl-imx6ull:~# ifconfig wlan0 192.168.0.10 netmask 255.255.255.0
root@fl-imx6ull:~# ifconfig wlan0 promisc
```

Note: To avoid gateway conflicts, you can first disable `eth0` and `eth1`, or remove their default gateways.

```text
ifconfig eth0 down
ifconfig eth1 down
```

## 4. Enabling the AP

```text
root@fl-imx6ull:~# udhcpd /etc/udhcpd.conf &
root@fl-imx6ull:~# hostapd -d /etc/hostapd.conf &
```

1. Mobile terminals such as phones can connect to the `flboard_ap` WiFi hotspot to access the Internet.
2. If you use a Huawei ME-909s module, first dial up according to the software manual, then configure the iptables forwarding rules to provide a hotspot through the 4G module.

## 5. Sharing 4G Data with Ethernet

## 1. 4G Dial-Up

If the 4G module is an EC20, use the following command to dial up:

```text
root@fl-imx6ull:~# quectel-CM  &
```

If the 4G module is an EC200N, use the following command to dial up:

```text
root@fl-imx6ull:~# fltest_4gCat1.sh  &
```

## 2. Configuring Forwarding

```text
echo 1 > /proc/sys/net/ipv4/ip_forward
iptables -t nat -A POSTROUTING -o usb0 -j MASQUERADE
```

## 3. Modifying the Configuration File

```text
vi /etc/udhcpd/udhcpd.conf
```

Change `interface` on line 11 to the network interface detected for the 4G module, for example `usb0`.

```text
# Sample udhcpd configuration file (/etc/udhcpd.conf)

# The start and end of the IP lease block

start           192.168.0.100   #default: 192.168.0.20
end             192.168.0.120   #default: 192.168.0.254

# The interface that udhcpd will use

interface       eth0           #default: eth0
```

Change `opt router` on line 88 to the IP of the network interface to forward to, for example `eth0`, whose default IP is `192.168.0.232`.

```text
#Examles
opt	dns	8.8.8.8
option	subnet	255.255.255.0
opt	router	192.168.0.232
opt	wins	192.168.10.10
option	dns	129.219.13.81	# appened to above DNS servers for a total of 3
option	domain	local
option	lease	864000		# 10 days of seconds

start 	192.168.0.100	#default: 192.168.0.20
end		192.168.0.120	#default: 192.168.0.254
```

## 4. Starting udhcpd

```text
root@fl-imx6ull:~# udhcpd /etc/udhcpd.conf &
```

## 5. Configuring the Client Device

```text
IP：192.168.0.100
route：192.168.0.232
```

## 6. Using AT Commands

```text
cat /dev/ttyUSB2 &
echo AT > /dev/ttyUSB2
echo ATE0 > /dev/ttyUSB2
echo AT+CPIN? > /dev/ttyUSB2
echo AT+CSQ > /dev/ttyUSB2
echo AT+CCID > /dev/ttyUSB2
echo AT+CGREG? > /dev/ttyUSB2
```

Taking the EC200 as an example, `ttyUSB1` in the EC200 series is used to send and receive AT commands.

```text
cat /dev/ttyUSB1 &
echo AT > /dev/ttyUSB1
echo ATE0 > /dev/ttyUSB1
echo AT+CPIN? > /dev/ttyUSB1
echo AT+CSQ > /dev/ttyUSB1
echo AT+CCID > /dev/ttyUSB1
```

When an AT command contains "=", refer to the following format:

```text
echo AT+QCFG=\"usbnet\" > /dev/ttyUSB2
```

## 7. APN Settings

```text
echo AT+CGDCONT? > /dev/ttyUSB2
echo AT+CGDCONT=,,\"cmnet\",,> /dev/ttyUSB2
```

## 8. Adding Virtual Serial Ports for a 4G Module

First obtain the VID and PID of the module: after inserting the module and powering on the board, run `lsusb` to query the USB device VID and PID, for example as shown below (if nothing is shown, check the hardware power supply or reset pin):

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-4g-usage/1773797820775_e6fea75b_1579_484a_9072_450d8acb6c3e.png)

The queried VID is `2c7c` and the PID is `0900`.

Open `drivers/usb/serial/option.c` in the kernel source and add the entry at the following location:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/interface-usage/okmx6ulx-linux4-1-15-4g-usage/1773797987944_afebe57a_61f2_448c_aa2f_ec2068b0d8c0.png)

After adding it, recompile and flash the kernel; the corresponding `ttyUSB` nodes appear under `/dev`.

### Attachments

Quectel AT Commands Manual:

[Quectel_EC20_R2.1_AT_Commands_Manual_V1.0.pdf](https://forlinx-book.yuque.com/attachments/yuque/0/2024/pdf/43558080/1726123604112-f5d05bd6-790c-4349-a1e5-4a260aff72a9.pdf)

[Quectel_EC200x_Series_AT_Commands_Manual_V1.0.pdf](https://forlinx-book.yuque.com/attachments/yuque/0/2024/pdf/43558080/1726123614660-83d2ce6c-96f9-4225-8f13-054b5616e81b.pdf)
