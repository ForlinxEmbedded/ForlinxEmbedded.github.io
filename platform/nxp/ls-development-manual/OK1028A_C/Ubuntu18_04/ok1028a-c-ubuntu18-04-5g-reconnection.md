# OK1028A-C Ubuntu 18.04 5G Disconnection and Reconnection

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Forlinx OK1028A-C platform. Other platforms may also reference it if they provide the crontab service.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 01/09/2022 | V1.0 | Initial Version |

## 1. 5G Disconnection and Reconnection

## 1.1 Overview

In practical use, the 5G dial-up script may be killed by another application, causing the 5G connection to fail. This document describes how OK1028A-C implements 5G reconnection using the crontab service. Other platforms with the crontab service can also refer to it.

## 1.2 Modification Procedure

### 1.2.1 Editing the Script

First, create the `net.sh` script in the `/home/root` directory.

```text

root@localhost:~# vi ./net.sh 
//script contents
#！/bin/bash
ping -c 2 8.8.8.8
if [ $? -eq 0 ]
then
		echo "net alive"
currTime=$(date +"%s")   //output the current time
currTime=$(date +"%Y-%m-%d %T") 
echo $currTime

else
	/root/Net_Tools/quectel-CM &  //absolute path of the dial-up script
fi
//grant execute permission
root@localhost:~# chmod 777 ./net.sh

```

### **1.2.2 Adding the Execution Command**

Open `/etc/crontab` and add the following content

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
* *       * * *      root    /root/net.sh        
#

```

### **1.2.3 Starting the Service**

After configuration, run `systemctl status cron.service` to check whether the service is running. If not, run `/etc/init.d/cron restart` to restart it.

```text

root@localhost:~# systemctl status cron.service				//check the service status
● cron.service - Regular background program processing daemon
Loaded: loaded (/lib/systemd/system/cron.service; enabled; vendor preset: enabled)
Active: active (running) since Tue 2022-06-28 16:30:54 CST; 13s ago
Docs: man:cron(8)
Main PID: 5736 (cron)
Tasks: 1 (limit: 2231)
CGroup: /system.slice/cron.service
└─5736 /usr/sbin/cron -f

Jun 28 16:30:54 localhost cron[5736]: (CRON) INFO (pidfile fd = 3)
Jun 28 16:30:54 localhost cron[5736]: (CRON) INFO (Skipping @reboot jobs -- not system startup)
Jun 28 16:31:01 localhost CRON[5740]: pam_unix(cron:session): session opened for user root by (uid=0)
Jun 28 16:31:01 localhost CRON[5739]: pam_unix(cron:session): session opened for user root by (uid=0)
Jun 28 16:31:01 localhost CRON[5741]: (root) CMD (/root/net.sh)
Jun 28 16:31:01 localhost CRON[5742]: (root) CMD (/root/net.sh)
Jun 28 16:31:02 localhost CRON[5740]: (CRON) info (No MTA installed, discarding output)
Jun 28 16:31:02 localhost CRON[5739]: (CRON) info (No MTA installed, discarding output)
Jun 28 16:31:02 localhost CRON[5739]: pam_unix(cron:session): session closed for user root
Jun 28 16:31:02 localhost CRON[5740]: pam_unix(cron:session): session closed for user root
root@localhost:~# systemctl stop cron.service				//stop the service
root@localhost:~# systemctl start cron.service				//start the service
root@localhost:~# systemctl enable cron.service				//enable the service

```

After confirming the service is running normally, reboot the development board. You will see that the dial-up script re-establishes the connection about one minute after a drop.

## **1.3 Command Description**

With the `crontab` command, you can execute specified system commands or shell scripts at fixed intervals. Interval units can be minutes, hours, days, months, and days of the week.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-5g-reconnection/1722043910534_87a2e2a4_cc5a_4375_a560_ebdf1b4275f3.png)

minute: minutes, any integer from 0 to 59.

hour: hours, any integer from 0 to 23.

day: day of the month, any integer from 1 to 31.

month: month, any integer from 1 to 12.

week: day of the week, any integer from 0 to 7, where 0 or 7 represents Sunday.

command: the command to execute; it can be a system command or a script written by the user.

Asterisk (*): means "every"; for example, `*` in the month field means the command runs every month.

Comma (,): separates a list of values, for example "1,3,5,7,9".

Hyphen (-): indicates a range, for example "2-6" means "2,3,4,5,6".
