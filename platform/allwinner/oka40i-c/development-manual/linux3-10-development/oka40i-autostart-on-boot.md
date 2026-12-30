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

### 1. Boot Startup Overview

The first user process executed after the file system starts is `init`.

The `init` process parses `etc/inittab` and executes the child processes listed in it. Open the `inittab` file in the file system:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-autostart-on-boot/1719456903372_eb9eac05_c5ea_4e21_9818_7b00167aef41.png)

On line 24, the `sysinit` process runs first, followed by the `/etc/init.d/rcS` script.

Open the `/etc/init.d/rcS` script: (only part of the script is shown below for explanation)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-autostart-on-boot/1719456903630_14e3052c_fc4b_481d_8d70_9d813c142b2d.png)

The `/etc/init.d/auto_config_network` script sets the factory IP address.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-autostart-on-boot/1719456903848_10eaf038_8b37_465f_92c1_bbe42d0dc30d.png)

```text
/etc/init.d/S50sshd start			# start SSH 
/etc/init.d/S50telnet start		# start Telnet 
/etc/init.d/S70vsftpd start		# start VSFTP 
/usr/sbin/boa									# start the Web server
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-autostart-on-boot/1719456904136_3c7dc872_9ec4_4fa4_bb72_9502d5ac5389.png)

This script runs some tslib-related processes.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-autostart-on-boot/1719456904398_dd454d04_d55e_4a1c_9ebb_760cda936aaa.png)

```text
/adb.sh					# ADB service /bin/adb-service 
/autorun.sh			# boot auto-start script
```

Open `/etc/autorun.sh` mentioned above to view it.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-autostart-on-boot/1719456904608_d6060c44_1243_472d_a2ff_ab676307bc03.png)

```text
. /qt5.9.sh						# environment variable configuration
/etc/launch_qt.sh &		# run calibration programs, the desktop program, etc.
```

### 2. Adding a Boot Auto-Start Program

Normally we add our own auto-start programs or commands to `/autorun.sh`.

Example:

You can put the watchdog process into `/autorun.sh` so it starts automatically on reboot; check it with `ps -ef`.

The periodic watchdog feeding command is `/usr/bin/watchdog /dev/watchdog keepalive 10 &`; add it to the script as shown below.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-autostart-on-boot/1719456904799_51df291c_ce13_4298_8580_aacf4ec60229.png)

Then run `sync` to flush it to disk.

Reboot the development board and check the process.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-autostart-on-boot/1719456905051_7955a1f2_9065_460a_84c1_a130e48b92c1.png)

This confirms that auto-start succeeded.

### 3. Automatic Login at Boot

The file system currently provided in the user materials requires user login before operation on the board. Some customers want automatic login without manual input. We tested the following method to achieve automatic login.

Modification method: edit the configuration file `/etc/inittab` in the file system.

Source path: `lichee/out/sun8iw11p1/linux/common/buildroot/target/`

forlinx@forlinx:~/work/lichee/out/sun8iw11p1/linux/common/buildroot/target$ vi etc/inittab

Modify line 27; after modification:

```text
ttyS0::respawn:/sbin/getty -n -l /bin/autologin ttyS0 115200 vt100
```

As shown in the figure, comment out the original code and replace it with the code above.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/linux3-10-development/oka40i-autostart-on-boot/1719471893976_5f6ebd79_e31f_4d60_b6ef_1281150d11eb.png)

After modification, repackage the file system, generate the image, and reflash it.

### 4. Disabling the Boot Auto-Start Program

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
