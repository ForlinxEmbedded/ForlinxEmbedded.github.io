# OKA40i Auto-Start on Boot Application Note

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
| 13/11/2024 | V1.1 | Added the method for disabling boot auto-start programs. |

## Overview

This document introduces auto-start on boot on the OKA40i-C development board; users can refer to it for operation.

## Boot Auto-Start

This section introduces the A40I boot auto-start process, using the watchdog process as an example.

## 1. Boot Startup Overview

The first user process executed after the file system starts is `init`.

The `init` process parses `etc/inittab` and executes the child processes listed in it. Open the `inittab` file in the file system:

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719456903372-eb9eac05-c5ea-4e21-9818-7b00167aef41.png)

On line 24, the `sysinit` process runs first, followed by the `/etc/init.d/rcS` script.

Open the `/etc/init.d/rcS` script: (only part of the script is shown below for explanation)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719456903630-14e3052c-fc4b-481d-8d70-9d813c142b2d.png)

The `/etc/init.d/auto_config_network` script sets the factory IP address.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719456903848-10eaf038-8b37-465f-92c1-bbe42d0dc30d.png)

```text
/etc/init.d/S50sshd start			# start SSH 
/etc/init.d/S50telnet start		# start Telnet 
/etc/init.d/S70vsftpd start		# start VSFTP 
/usr/sbin/boa									# start the Web server
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719456904136-3c7dc872-9ec4-4fa4-bb72-9502d5ac5389.png)

This script runs some tslib-related processes.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719456904398-dd454d04-d55e-4a1c-9ebb-760cda936aaa.png)

```text
/adb.sh					# ADB service /bin/adb-service 
/autorun.sh			# boot auto-start script
```

Open `/etc/autorun.sh` mentioned above to view it.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719456904608-d6060c44-1243-472d-a2ff-ab676307bc03.png)

```text
. /qt5.9.sh						# environment variable configuration
/etc/launch_qt.sh &		# run calibration programs, the desktop program, etc.
```

## 2. Adding a Boot Auto-Start Program

Normally we add our own auto-start programs or commands to `/autorun.sh`.

Example:

You can put the watchdog process into `/autorun.sh` so it starts automatically on reboot; check it with `ps -ef`.

The periodic watchdog feeding command is `/usr/bin/watchdog /dev/watchdog keepalive 10 &`; add it to the script as shown below.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719456904799-51df291c-ce13-4298-8580-aacf4ec60229.png)

Then run `sync` to flush it to disk.

Reboot the development board and check the process.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719456905051-7955a1f2-9065-460a-84c1-a130e48b92c1.png)

This confirms that auto-start succeeded.

## 3. Automatic Login at Boot

The file system currently provided in the user materials requires user login before operation on the board. Some customers want automatic login without manual input. We tested the following method to achieve automatic login.

Modification method: edit the configuration file `/etc/inittab` in the file system.

Source path: `lichee/out/sun8iw11p1/linux/common/buildroot/target/`

forlinx@forlinx:~/work/lichee/out/sun8iw11p1/linux/common/buildroot/target$ vi etc/inittab

Modify line 27; after modification:

```text
ttyS0::respawn:/sbin/getty -n -l /bin/autologin ttyS0 115200 vt100
```

As shown in the figure, comment out the original code and replace it with the code above.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719471893976-5f6ebd79-e31f-4d60-b6ef-1281150d11eb.png)

After modification, repackage the file system, generate the image, and reflash it.

## 4. Disabling the Boot Auto-Start Program

The A40i Linux system automatically launches the desktop at boot. To disable this, modify `/etc/init.d/runqt` as follows:

```text
#!/bin/sh
killall Launcher MediaUI CameraUI
. /qt5.9.sh
echo 0,0 > /sys/class/disp/disp/attr/fb2ui
#FRAMEBUFFER=/dev/fb0 /Launcher >/dev/null & # comment out this line to disable this function
#FRAMEBUFFER=/dev/fb1 /MediaUI  >/dev/null & # comment out this line to disable this function
#FRAMEBUFFER=/dev/fb2 /CameraUI >/dev/null & # comment out this line to disable this function
echo Launcher, > /sys/inputFocus/write
```

After modification, restart and you will see that the UI program does not start automatically.
