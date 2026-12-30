# OK1028A-C Ubuntu 18.04 Auto-Start at Boot

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Forlinx **OK1028A-C Ubuntu 18.04** platform. Other platforms may also reference it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/04/2022 | V1.0 | Initial Version |

## 1. Auto-Starting Applications at Boot

This section describes how to configure any application to start automatically at boot using systemd.

## 1.1 Creating the Script and Changing Permissions

```text

root@forlinx:~# echo '#!/bin/sh'  >>  /helloworld.sh
root@forlinx:~# echo 'gst-play-1.0 /forlinx/media/test.mp3'  >>  /helloworld.sh
root@forlinx:~# chmod  777  /helloworld.sh

```

## 1.2 Creating the Service File

```text

root@forlinx:~# cd  /lib/systemd/system
root@forlinx:~# vi  helloworld.service
[Unit]
Description=helloworld
After=basic.service X.service thermal-zone-init.service
[Service]
ExecStart=/helloworld.sh
[Install]
WantedBy=multi-user.target

```

In the `Description` line, enter the service name; in `ExecStart`, enter the absolute path of the executable.

## 1.3 Enabling the Service File

After saving and exiting, run the following commands in the terminal:

```text

root@forlinx:~# systemctl  -f  enable  /lib/systemd/system/helloworld.service

```

The new auto-start service is now active. After rebooting the development board, the program runs automatically and audio output can be heard on the default audio device.

## 2. Creating a Boot Logo

The OK1028A-C platform supports a boot logo in 8-bit indexed BMP format. The following briefly describes how to create a boot logo using Photoshop.

## 2.1 Editing the Image

First, open an ordinary image in Photoshop.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-auto-start-at-boot/1722049744555_7047da04_af2c_44b5_a8d5_d5f61036ae50.png)

## 2.2 Changing the Color Mode

Click Image > Mode and change RGB color to Indexed Color.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-auto-start-at-boot/1722049762879_e35fc84a_197b_4909_ba40_004d0bc3899a.png)

## 2.3 Confirming the Dialog Box

Click OK directly in the "Indexed Color" dialog box that appears.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-auto-start-at-boot/1722049834305_2afd2b24_4b6f_48f6_8b6b_d6603973beab.png)

## 2.4 Finishing and Saving

When finished, select Save As from the File menu and save it as `logo.bmp`.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-auto-start-at-boot/1722049848966_725a637c_786c_43fb_83c2_5d6e4c1eb150.png)

## 3. Auto-Starting a Qt Application at Boot

## 3.1 Checking the Service Status

The demo interface on the 1028 board is implemented by the `marix.service` service. Check the status of `marix.service`.

```text

root@forlinx:~# systemctl status matrix.service
● matrix.service - matrix-browser
Loaded: loaded (/lib/systemd/system/matrix.service; enabled; vendor preset: enabled)
Active: active (running) since Wed 2022-03-30 08:47:12 CST; 7min ago
Main PID: 529 (matrix-browser.)
Tasks: 9 (limit: 1978)
CGroup: /system.slice/matrix.service
├─529 /bin/bash /usr/bin/matrix-browser.sh
└─541 /usr/bin/matrix-browser 127.0.0.1

Mar 30 08:47:12 forlinx systemd[1]: Started matrix-browser.
Mar 30 08:47:13 forlinx matrix-browser.sh[529]: libpng warning: iCCP: known incorrect sRGB profile
Mar 30 08:47:13 forlinx matrix-browser.sh[529]: libpng warning: iCCP: known incorrect sRGB profile
Mar 30 08:47:14 forlinx matrix-browser.sh[529]: Using Wayland-EGL
Mar 30 08:47:14 forlinx matrix-browser.sh[529]: Using the 'xdg-shell-v6' shell integration

```

## 3.2 Modifying the Script

You can see that it is implemented through the `/usr/bin/matrix-browser.sh` script, as shown below

```text

root@forlinx:~# cat /usr/bin/matrix-browser.sh
#!/bin/bash
touch /usr/share/matrix-gui-2.0/js/*
touch /usr/share/matrix-gui-2.0/css/*

. /etc/profile.d/weston.sh

/usr/bin/matrix-browser 127.0.0.1

```

You can modify the `matrix-browser.sh` script to auto-start an individual Qt application at boot. The following uses auto-starting the 4G Qt application as an example.

```text

root@forlinx:~# vi /usr/bin/matrix-browser.sh
#!/bin/bash
touch /usr/share/matrix-gui-2.0/js/*
touch /usr/share/matrix-gui-2.0/css/*

. /etc/profile.d/weston.sh

#/usr/bin/matrix-browser 127.0.0.1
/usr/bin/fltest_qt_4g

```

## 3.3 Saving and Verifying

Save and exit, then reboot; the Qt application will start automatically at boot, as shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu18_04/ok1028a-c-ubuntu18-04-auto-start-at-boot/1722049987571_1b1d1d80_4fe8_4f07_8c11_11da48a90a58.png)
