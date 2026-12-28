# OKMX8MM Linux 4.14.78 Power-On Autostart Program Configuration

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

> **Note:** Verified on the OKMX8MM platform. Other platforms and systems may refer to it and make adjustments as needed.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 03/06/2025 | V1.0 | Initial Version |

## Overview

This document describes how to implement power-on autostart programs on the OKMX8MM Linux 4.14.78 system.

## Chapter 1 Power-On Autostart Program Configuration

### Automatically Playing Audio at Boot

This section describes how to configure an arbitrary power-on autostart program using systemd.

Power on OKMX8MM, enter `/home/root/` in the board terminal, and run the following command to create a script file and change its permissions:

```plain
root@okmx8mm:~# echo '#!/bin/sh'  >>  /home/root/helloworld.sh
root@okmx8mm:~# echo 'gst-play-1.0 /home/forlinx/audio/test.mp3' >> \
/home/root/helloworld.sh
root@okmx8mm:~# chmod 777 /home/root/helloworld.sh
```

Enter `/lib/systemd/system/` and create a new `helloworld.service` file:

```plain
root@okmx8mm:~# cd /lib/systemd/system
root@okmx8mm:~# vi helloworld.service
```

File content:

```plain
[Unit]
Description=helloworld
After=basic.service X.service thermal-zone-init.service
[Service]
ExecStart=/home/root/helloworld.sh
[Install]
WantedBy=multi-user.target
```

In the `Description` line, enter the service name; in `ExecStart`, enter the absolute path of the executable.

After saving and exiting, run the following command in the terminal:

```plain
root@okmx8mm:~# systemctl -f enable /lib/systemd/system/helloworld.service
```

The new autostart service is now active. After rebooting the board, the program runs automatically and audio output can be heard on the default audio device.

### Autostarting a Qt Program at Power-On

Take autostarting `simplebrowser` under `/usr/bin/qt5/` as an example:

```plain
root@okmx8mm:~# vi /etc/autorun.sh
root@okmx8mm:~# chmod 777 /etc/autorun.sh
```

Modify it to the following content (the highlighted lines are the fields to add):

```plain
#!/bin/bash
for sh in /etc/profile.d/*.sh ; do
[ -r "$sh" ] && . "$sh"
done

sleep 1
/usr/bin/qt5/simplebrowser
```

After saving and exiting, add the service:

```plain
root@okmx8mm:~# vi /lib/systemd/system/autorun.service
```

Service content:

```plain
[Unit]
Description=Matrix GUI
After=weston.service
Requires=weston.service
Before=graphical.target

[Service]
Type=forking
Restart=no
TimeoutSec=5min
IgnoreSIGPIPE=no
KillMode=process
GuessMainPID=no
RemainAfterExit=yes
ExecStart=/etc/autorun.sh
[Install]
WantedBy=multi-user.target
```

Enable autostart of the service and print status information:

```plain
root@okmx8mm:~# systemctl -f enable /lib/systemd/system/autorun.service
Created symlink /etc/systemd/system/multi-user.target.wants/autorun.service → /lib/systemd/system/autorun.service.
```
