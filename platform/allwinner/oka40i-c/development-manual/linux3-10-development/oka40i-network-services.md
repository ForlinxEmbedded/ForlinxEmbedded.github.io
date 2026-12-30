# OKA40i Network Services Application Note

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKA40i-C platforms running Linux 3.10. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 12/03/2021 | V1.0 | Initial Version |
| 30/08/2022 | V1.1 | Added dual-NIC configuration with same-subnet IPs so that 4G and Ethernet can access the network simultaneously. |
| 21/08/2023 | V1.2 | Added the method for downloading the kernel via TFTP and loading the NFS file system in U-Boot. |

## Overview

This document introduces how to use network services on the OKA40i-C development board; users can refer to it for operation.

## I. Boa Server

Boa is a very compact Web server whose executable is only about 60 KB. As a single-task Web server, Boa handles user requests sequentially and does not fork new processes for concurrent connections. However, Boa supports CGI and can fork a process to execute CGI programs; its design goals are speed and security. Official website: [http://www.boa.org/](http://www.boa.org/)

### 1.1 Boa Configuration File

The Boa configuration file is `/etc/boa/boa.conf`, which contains some common parameters.

```text
Port 80															# the listening port number; defaults to 80 and normally needs no change
Group nogroup
User nobody													# these two settings specify the owner and group Boa runs as, determining its permissions
ErrorLog /var/log/boa/error_log			# error log
AccessLog /var/log/boa/access_log		# access log
```

If a log file path does not start with `/`, it is relative to the server root path. Use `/dev/null` if no error log is needed. When setting the paths below, be sure to create the `/var/log/boa` directory.

```text
DocumentRoot /var/www											# important: directory storing HTML files; if it does not start with /, it is relative to the server root
ScriptAlias /cgi-bin/ /usr/lib/cgi-bin/		# /usr/lib/cgi-bin/ is the absolute path where CGI programs are placed for Boa; /cgi-bin/ is the CGI URL submitted by the client in a web page; e.g. place app.cgi in /usr/lib/cgi-bin/ on the board and access https://192.168.0.232/cgi-bin/app.cgi(example only; this file does not actually exist)
VerboseCGILogs														# whether to log CGI execution information
ServerName www.your.org.here							# server name
Alias /doc /usr/doc												# add an alias for the path
```

Other parameters are not listed one by one; refer to the comments in the file.

### 1.2 CGI Application Test Demo

CGI is a specification for external programs run by a Web server; programs written to CGI can extend server functionality. CGI applications interact with browsers and can also communicate with external data sources such as database servers through database APIs, retrieving data from the database, formatting it as HTML, and sending it to the browser, or storing data received from the browser into the database.

2.1. Configuring the Server

First run `# boa`.

Then browse **http://192.168.0.232/** in a PC browser (the IP here is the development board IP).

If the page loads without errors, Boa is running properly.

2.2. Placing the Programs

We provide the `ajax_cgi` archive.

- The `boa` folder contains the `boa.conf` configuration file

- The `cgi-bin` folder contains the CGI program

- `index.html` and `xmlhttpreq.js` are HTML files

Replace the original `boa.conf` on the A40i board at `/etc/boa/boa.conf` with the provided one.

Place the file inside `cgi-bin` at `/usr/lib/cgi-bin/app.cgi`.

Place `index.html` and `xmlhttpreq.js` in `/var/www/ajax/`.

The parameters have already been modified, e.g. owner and group changed to `root`; otherwise access fails...

Modify file attributes and permissions:

```text
chown root: root /var/www/ajax/*
chown root: root /usr/lib/cgi-bin/app.cgi
chmod  o+x /usr/lib/cgi-bin/app.cgi
chmod  o+r /usr/lib/cgi-bin/app.cgi
```

2.3. Starting the Boa Test

First run `# boa`.

Then browse **http://192.168.0.232/ajax/** in a PC browser (a trailing `/` is required, otherwise access fails).

2.4. Development and Debugging Code Notes

When `VerboseCGILogs` is enabled in the configuration file, debug information is generated in `access_log` and `error_log`.

Turn off the program after debugging is complete; these two log files are needed during debugging.

Web Page Side

`<script language="JavaScript" src="xmlhttpreq.js"></script>` indicates the script run by `xmlhttpreq.js`.

`<p><input type="button" value="Get Time" onclick="sender()" /> </p>` — the Get Time button calls `sender()`.

`<p><input type="button" value="Set IP Address" onclick="configip()" /> </p>` — the Set IP Address button calls `configip()` to send the IP configuration request.

Special note: `index.html` and `xmlhttpreq.js` are downloaded and executed in the local browser; CGI is not downloaded to the local browser for execution.

JavaScript Application

Asynchronous time request

xhr.open("GET", "/cgi-bin/app.cgi?type=time&random="+Math.random(),true);

sends a request to the remote `app.cgi`, which returns the time to the Web browser.

After the remote Boa returns the correct data,

`var returnValue = xhr.responseText;` is the returned result.

Asynchronous IP setting request

```text
//configure the IP address
    var data={"name":"ipconfig"};
//ip_address
    var str_ip=document.getElementById("ip_address").value;
    data.address=str_ip;
    xhr.onreadystatechange=callback_configipFunction;
    //the cur_time parameter after test.cgi prevents Ajax page caching
    xhr.open("POST", "/cgi-bin/app.cgi?type=conf&random="+Math.random(),true);
    xhr.setRequestHeader("content-type","application/json");
    xhr.send(JSON.stringify(data));
```

sends an asynchronous JSON object to `app.cgi`.

The object content is `{"name":"ipconfig", "address":"192.168.0.232"}`.

The server receives this string, parses it, and configures the IP address.

On success, `{"status":"ok"}` is returned.

CGI Program Description

Code section 1

```text
item = cJSON_GetObjectItem(root, "address");//
           value=cJSON_Print(item);
           if(value!=0)
           {
               sprintf(str_configip,"ifconfig eth0 %s",value); 
               ret=system(str_configip);
           }
```

Code section 2

```text
if(ret==0)
       {
           char* retstr="{\"status\":\"ok\"}";
           printf("%s",retstr);  
       }else{
           char* retstr="{\"status\":\"error\"}";
           printf("%s",retstr);  
       }
```

Code section 1 parses the JSON to configure the network.

Code section 2 returns the execution result of the configuration.

Through this demo, customers can configure various hardware resources of the development board via a Web page.

## II. Setting Two NICs in the Same Subnet

This section describes the mechanism and solution for two Linux NICs on the same network.

### 2.1 Linux Dual-NIC Handling Mechanism

If the system has two independent NICs, `eth0` and `eth1`, with IPs in the same subnet, and you bring them up in order, traffic for the later `eth1` is automatically routed out through `eth0`; in other words, `eth0` effectively has two IP addresses. At this point, if a host PC connects to `eth0` via Ethernet cable, it can ping `eth1`'s IP even when no cable is connected to `eth1`.

This behavior is normal. It can be understood as Linux lacking the ability to correctly update the routing table when two NICs are configured in the same subnet, causing the situation above. Therefore, the best approach is to avoid such a configuration.

Of course, assigning two NICs to the same network is unreasonable, but special networking cases may arise, for example:

| | **IP Address** | **Subnet Mask** |
| --- | --- | --- |
| **Host PC** | 192.168.10.1 | 255.255.240.0 |
| **Target eth0** | 192.168.8.1 | 255.255.240.0 |
| **Target eth1** | 192.168.3.1 | 255.255.252.0 |

To determine whether two devices are on the same network, check whether their network numbers match. The network number is the bitwise AND of the IP address and subnet mask, so expand the IPs and subnet masks of the host and target:

11111111 11111111 11110000 00000000 255.255.240.0

11000000 10101000 00001010 00000001 192.168.10.1 (Host PC)

11000000 10101000 00001000 00000001 192.168.8.1 (Target eth0)

11111111 11111111 11111100 00000000 255.255.252.0

11000000 10101000 00000011 00000001 192.168.3.1 (Target eth1)

After the bitwise AND operation:

11000000 10101000 00000000 00000000 192.168.0.0 (Network Number)

The bitwise AND shows that they are actually on the same network, all with network number 192.168.0.0.

### 2.2 Setting Up a Firewall

The best solution to this problem is to configure a firewall. Two ways to add firewall rules are described below:

I. Blacklist

When the default chain policy is ACCEPT, rules in the chain should have actions DROP or REJECT, meaning only packets matching a rule are rejected and all unmatched packets are accepted by default — this is the blacklist mechanism.

Taking the case above as an example:

```text
iptables -A INPUT -s 192.168.10.1 -d 192.168.8.1 -j REJECT
```

That is, reject all traffic from 192.168.10.1 to 192.168.8.1.

II. Whitelist

When the default chain policy is DROP, rules in the chain should have action ACCEPT, meaning only packets matching a rule are allowed and all unmatched packets are rejected by default — this is the whitelist mechanism: only matched packets are permitted, all others are denied.

Flush all policies.

```text
iptables -F
```

Add a whitelist that allows only communication between the host PC and eth0.

```text
iptables -A INPUT -s 192.168.10.1 -d 192.168.8.1 -j ACCEPT
iptables -A INPUT -s 192.168.8.1 -d 192.168.10.1 -j ACCEPT
```

## III. Simultaneous Internet Access over 4G and Ethernet

1. Connect Ethernet and configure the IP address, MAC address, etc.

```text
ifconfig eth0 up
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-network-services/1719456827797_31712243_2ba4_452a_baf4_7bfdb93fecc0.png)

2. Connect 4G; the generated network interface is `usb0`.

```text
quectel-CM &
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-network-services/1719456828034_3c53acb6_dc78_4963_a945_06fe6139c26e.png)

3. Disable reverse path filtering.

When wired Ethernet, 4G, and Wi-Fi are all connected to the board, the routing table contains multiple default gateways. To give priority to one link for Internet access, modify the routing rules; the modified rules can ensure that the specified interface can reach the external network. However, a lower-priority link may fail to ping domain names because reverse path filtering is enabled by default: it checks whether the reverse path of each incoming packet is the best path and drops the packet if not.

Check reverse path filtering:

```text
sysctl -a | grep rp_filter
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-network-services/1719456828254_01c4b348_4d25_4b7f_a4fb_c3e29ab84318.png)

A value of 1 indicates strict reverse path filtering is enabled. Change `all.rp_filter` and `default.rp_filter` to 0 to disable it.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-network-services/1719456828559_e9c4749b_ce04_434a_8aa9_aac432f55e5d.png)

4. Routing table with multiple network links connected to the board:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-network-services/1719456828740_98e065e8_dcbe_4808_a837_05af3e542d50.png)

You can see that routes for Ethernet and 4G are generated automatically. For external access, the system chooses the faster gateway based on routing cache and speed. Linux supports setting default gateway priority using the `metric` parameter (hop count): when multiple default gateways exist, packets go through the interface with the lower metric.

Delete the highest-priority `usb0` route.

```text
route del default dev usb0
```

Add a routing rule so that traffic preferentially goes through Ethernet.

```text
route add default gw 10.59.170.242 dev usb0 metric 5
route add default gw 172.16.0.1 dev eth0 metric 3
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-network-services/1719456829021_1e4eeb72_b314_4e0a_ae9a_3bb63ae110fa.png)

At this point, dual-network Internet access is configured and traffic goes out preferentially over Ethernet.

5. To use Wi-Fi and Ethernet simultaneously, modify the Wi-Fi script and comment out the following section:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-network-services/1719456829293_8df4c308_4db7_49bb_b30b_57a59dca4834.png)

## IV. TFTP and NFS in the U-Boot Stage

### 4.1 Environment Configuration

Install and configure TFTP and NFS services on the provided development environment.

Installation command:

```text
tftp: sudo apt-get install tftp-hpa tftpd-hpa xinetd
ntp: sudo apt-get install nfs-kernel-server nfs-common portmap
```

After installation, configure as follows:

#### 4.1.1 TFTP Configuration

```text
# create the path
cd ~
mkdir tftpboot
chmod 777 tftpboot
# as root, modify /etc/default/tftpd-hpa as follows (mainly keep the paths consistent)
TFTP_USERNAME="tftp"
TFTP_DIRECTORY="/home/forlinx/tftpboot"
TFTP_ADDRESS="0.0.0.0: 69"
TFTP_OPTIONS="--secure -l -c -s"
# restart the service after modification
sudo /etc/init.d/xinetd reload
sudo /etc/init.d/xinetd restart
sudo /etc/init.d/tftpd-hpa restart
```

Test:

Create a new file in `/home/forlinx/tftpboot`, for example `abc`.

Switch to another directory and run `tftp 192.168.100.130` (local IP) and `get abc` (fetch the newly created file under `tftpboot`).

```text
tftp 192.168.100.130
tftp> get abc
```

A successful download confirms the configuration is correct.

#### 4.1.2 NFS Configuration

```text
# create the path
cd ~
mkdir nfs_rootfs
chmod 777 nfs_rootfs
# copy the file system from the source code into the nfs_rootfs folder
cp /home/forlinx/work/lichee/out/sun8iw11p1/linux/common/buildroot/target/*  /home/forlinx/nfs_rootfs
# modify the configuration
vi /home/forlinx/nfs_rootfs/etc/init.d/auto_config_network
# comment out the IP-setting code on the second line
sudo vi /etc/exports
# add the following content and save
/home/forlinx/nfs_rootfs *(rw,sync,no_root_squash)
# restart the service
sudo exportfs -rv
sudo systemctl restart portmap
sudo /etc/init.d/nfs-kernel-server restart
```

Test:

Run the mount command on the development board.

```text
mount -t nfs -o nolock,nfsvers=3,vers=3 192.168.100.130:/home/forlinx/nfs_rootfs  /mnt
```

You can see the previously copied file system under `/mnt`, indicating NFS mounting works normally.

### 4.2 Using TFTP and NFS

**1. After the board boots, press Space during U-Boot to enter the U-Boot command line.**

**2. Set the IP:**

```text
# set the MAC address
setenv ethaddr 36: c9: e3: f1: b8: 05
# set the development board IP
setenv ipaddr 192.168.100.101
# set the server IP
setenv serverip 192.168.100.130
# set the gateway
setenv gateway 192.168.100.1
```

**3. Set boot parameters and boot**

```text
setenv mmc_root /dev/nfs rw ip=${ipaddr}:${serverip}:${gateway}:255.255.255.0::eth0: off nfsroot=${serverip}:/home/forlinx/nfs_rootfs,nolock,nfsvers=3
run setargs_mmc
# download the kernel and boot (copy boot.fex from tools/pack/out in the SDK to the tftpboot directory created when configuring TFTP; if boot.fex is absent, rebuild and package the image to generate it)
tftp 0x40007800 boot.fex;boota 0x40007800
```

The system downloads the kernel, boots, and mounts the NFS file system.

## Attachments
