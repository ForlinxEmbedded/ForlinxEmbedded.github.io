# OK62xx-C Auto-Start on Boot and Desktop Configuration

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OK62xx platforms running Linux 6.1.33. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

## Overview

This document describes how to configure auto-start and desktop settings on OK62xx series development boards; users can refer to it for operation.

## 1. Auto-Starting a Qt Application at Boot

Auto-starting a Qt application at boot using the `autorun.sh` version.

autorun.sh：/etc/autorun.sh

First, disable the desktop application:

```text
root@OK62xx:~# systemctl disable matrix-gui-2.0 
root@OK62xx:~# mv /etc/init.d/matrix-gui-2.0 /etc/init.d/matrix-gui-2.0.bak
root@OK62xx:~# vi /etc/autorun.sh
```

Note:

The modified startup script is as follows:

```text
#! /bin/sh
# Add /sbin & co to $PATH for the root user
export PATH=$PATH:/usr/local/sbin:/usr/sbin:/sbin
# Set the prompt for bash and ash (no other shells known to be in use here)
[ -z "$PS1" ] || PS1='\u@\h:\w\$ '

if [ -d /etc/profile.d ]; then
for i in /etc/profile.d/*.sh; do
if [ -f $i -a -r $i ]; then
. $i
fi
done
unset i
fi
sleep 1
/usr/bin/fltest_qt_4g   // replace with your own application
#exit 0
```

## 2. Auto-Starting Multiple Qt Applications at Boot

Auto-start two Qt applications at boot in a specific order.

Boot auto-start generally uses the `autorun.sh` script and `autorun.service` service. A single startup script cannot launch two applications in sequence, so create an additional auto-start service and use different delays to control the startup order.

File locations to modify:

autorun.service：/lib/systemd/system/autorun.service

autorun.sh：/etc/autorun.sh

Create the files `autorun2.sh` and `autorun2.service` in the corresponding locations:

autorun.service：

```text
[Unit]
Description=autorun
After=basic.service
[Service]
ExecStart=/etc/autorun.sh
[Install]
WantedBy=multi-user.target
```

autorun2.service：

```text
[Unit]
Description=autorun2
After=autorun.service
[Service]
ExecStart=/etc/autorun2.sh
[Install]
WantedBy=multi-user.target
```

Then enable them:

```text
root@OK62xx:~# systemctl enable autorun2.service
```

`autorun.sh` has the same content as `autorun.sh` in section 1 (Auto-Starting a Qt Application at Boot).

Modify `autorun2.sh`:

The startup script is as follows:

```text
#! /bin/sh
## Add /sbin & co to $PATH for the root user
export PATH=$PATH:/usr/local/sbin:/usr/sbin:/sbin
## Set the prompt for bash and ash (no other shells known to be in use here)
[ -z "$PS1" ] || PS1='\u@\h:\w\$ '

if [ -d /etc/profile.d ]; then
for i in /etc/profile.d/*.sh; do
if [ -f $i -a -r $i ]; then
. $i
fi
done
unset i
fi
sleep 3
/usr/bin/fltest_qt_rtc
#exit 0
```

After adding `autorun2.sh`, remember to grant execute permissions, otherwise startup will fail.

Add the corresponding application at the appropriate location; the rest of the code is the same as above.

`sleep 3` // set to 3 or greater for normal operation; values below 3 may cause a crash or exit.

/usr/bin/fltest_qt_rtc

The script with the smaller `sleep` value starts first and the one with the larger value starts later; a value of 4 is generally sufficient.

## 3. Auto-Starting a Qt Application at Boot (Profile Version)

Configure automatic login as the `root` user at boot.

```text
root@ok62xx:~# vi /lib/systemd/system/serial-getty@.service
```

Add: `ExecStart=-/sbin/agetty -a root %I 115200 $TERM`

Run `sync`, save, and reboot.

The modified content is as follows:

Note: check the modified configuration; incorrect parameters will prevent the system from booting and require reflashing the system.

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/file-system/ok62xx-c-autostart-and-desktop/1718323664410_bed8c73c_659a_4b54_9012_686dab421834.png)

Because `autorun.sh` runs very early, the application may fail to start before the user logs in, so this script is not used for application auto-start here. `/etc/profile` is executed when a user logs in: the system reads `/etc/profile` and executes its commands and settings. Its contents apply to all users, including administrators and regular users, so applications that must start automatically can be added to this script.

```text
root@ok6254:~# vi /etc/profile
```

Add the following at the end of the file:

```text
/usr/bin/fltest_qt_watchdog //application to be started automatically by the user

root@ok6254:~# sync
```

## 4. Auto-Starting a Command-Line Application at Boot

Auto-starting a command-line application at boot (profile version).

Configure automatic login as the `root` user at boot.

```text
root@ok6254:~# vi /lib/systemd/system/serial-getty@.service
```

Add: `ExecStart=-/sbin/agetty -a root %I 115200 $TERM`

```text
root@ok6254:~# sync
```

The modified content is as follows:

Note: check the modified configuration; incorrect parameters will prevent the system from booting and require reflashing the system.

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/file-system/ok62xx-c-autostart-and-desktop/1718323664643_eccfb105_c8b3_4e89_b935_4bab8555a7df.png)

`/etc/profile` is executed when a user logs in. Add the path of the application you want to start automatically at the end of the file.

Example: `/home/root/fm_id6_server`

## 5. Adding a Qt Program

Note: delete the existing cache file before modifying or adding Qt programs.

```text
/usr/share/matrix-gui-2.0/json.txt
```

Use `cd` to enter `/usr/share/matrix-gui-2.0/apps/`; all Qt-related desktop icons are displayed from this directory.

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/file-system/ok62xx-c-autostart-and-desktop/1718323673416_03be280e_f853_48d2_b007_7cb0cd34a608.png)

Create the `qt5_xx` directory and create `qt5_xx.desktop` inside it.

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/file-system/ok62xx-c-autostart-and-desktop/1718323673645_da3f33cb_8a96_4033_9bb3_0112e5d1159b.png)

If this guide was helpful, please give it a like.
