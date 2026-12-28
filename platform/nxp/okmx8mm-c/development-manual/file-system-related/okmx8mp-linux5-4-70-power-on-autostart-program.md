# OKMX8MP Linux 5.4.70 Power-On Autostart Program Configuration

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

> **Note:** Verified on the OKMX8MP platform. Other platforms and systems may refer to it and make adjustments as needed.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 13/01/2025 | V1.0 | Initial Version |

## Overview

This document describes how to configure an arbitrary power-on autostart program using systemd on the OKMX8MP Linux 5.4.70 system.

## 1.1 Automatically Playing Audio at Boot

Power on OKMX8MPQ-C, enter `/home/root/` in the board terminal, and run the following command to create a script file and change its permissions:

```plain
root@OK8MP:~# echo '#!/bin/sh' >> /etc/autorun.sh
root@OK8MP:~# echo 'gst-play-1.0 /media/forlinx/audio/test.mp3' >> /etc/autorun.sh
root@OK8MP:~# cat /etc/autorun.sh
#!/bin/bash
gst-play-1.0 /media/forlinx/audio/test.mp3

root@OK8MP:~# root@OK8MP:~# chmod 777 /etc/autorun.sh
```

Enter `/lib/systemd/system/` and create a new `autorun.service` file as follows:

```plain
root@OK8MP:~# cd /lib/systemd/system
root@OK8MP:/lib/systemd/system# vi autorun.service
```

File content:

```plain
[Unit]
Description=autorun
After=basic.service X.service thermal-zone-init.service
[Service]
ExecStart=/etc/autorun.sh
[Install]
WantedBy=multi-user.target
```

In the `Description` line, enter the service name; in `ExecStart`, enter the absolute path of the executable.

After saving and exiting, run the following command in the terminal:

```plain
root@OK8MP:~# systemctl -f enable /lib/systemd/system/autorun.service
Created symlink /etc/systemd/system/multi-user.target.wants/autorun.service -> /lib/systemd/system/autorun.service.
root@OK8MP:~# sync
```

The new autostart service is now active. After rebooting the board, the program runs automatically and audio output can be heard on the default audio device.

To stop audio playback, run the following command:

```plain
root@OK8MP:~# ps -ef
【……】
root         294       2  0 21:47 ?        00:00:00 [kworker/2:3-cgroup_destroy]
root         358       1  0 21:47 ?        00:00:00 /usr/sbin/atd -f
root         371       1  0 21:47 ?        00:00:00 /bin/sh /etc/autorun.sh
root         372     371  4 21:47 ?        00:00:02 gst-play-1.0 /media/forlinx/audio/test.mp3
root         385       1  0 21:47 ?        00:00:00 /usr/sbin/crond -n
【……】
root@OK8MP:~# kill 371
```

## 1.2 Autostarting an Application

Write the following content into the `/etc/autorun.sh` script mentioned above:

```plain
#!/bin/bash

. /etc/profile.d/weston.sh
. /etc/profile.d/qt5.sh

sleep 3

/usr/bin/fltest_qt_4g
```

And disable the default desktop with the following command:

```plain
root@OK8MP:~# systemctl disable matrix.service
Removed /etc/systemd/system/multi-user.target.wants/matrix.service.
```

After completing the settings and enabling the service as described above, reboot to autostart the user application.

+ **Note: To completely disable autostart, run the following command in the terminal:**

```plain
root@OK8MP:~# systemctl disable /lib/systemd/system/autorun.service
Warning: Can't execute disable on the unit file path. Proceeding with the unit name.
Removed /etc/systemd/system/multi-user.target.wants/autorun.service.
root@OK8MP:~# systemctl enable matrix.service
```

The service will now be disabled at boot, and the program will no longer run automatically after reboot.
