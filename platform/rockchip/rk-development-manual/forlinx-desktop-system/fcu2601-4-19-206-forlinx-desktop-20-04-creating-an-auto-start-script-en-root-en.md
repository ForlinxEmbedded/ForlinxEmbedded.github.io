# FCU2601 4.19.206 Forlinx Desktop 20.04 Creating an auto start script

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.


## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 17/06/2025 | V1.0 | Initial release |

## Overview

This method applies to the FCU2601 Forlinx Desktop 20.04 R3 system.
It creates an auto-start script so that the system automatically performs the configured actions at boot.

## 1. Introduction
The FCU2601 Forlinx Desktop 20.04 system is special due to internal service dependencies, so using `rc.local` for auto-start scripts is not recommended.

Instead, create a dedicated auto-start service. This document describes the exact procedure.

## 2. Procedure
### 2.1 Creating the Service Configuration File
Create the service configuration file with the following command:

```plain
root@FCU2601:~# vi /lib/systemd/system/start.service
```

Enter the following content in the file and save:

```plain
[Unit]
Description=/etc/start.local Compatibility
ConditionFileIsExecutable=/etc/start.local
After=network.target
[Service]
Type=forking
ExecStart=/etc/start.local start
TimeoutSec=0
RemainAfterExit=yes
GuessMainPID=no
[Install]
WantedBy=multi-user.target
Alias=start.service
```

Meaning of the three sections above:

`[Unit]`: startup order and dependencies

`[Service]`: startup behavior, how to start, and the service type

`[Install]`: defines how to install the configuration, i.e., how to enable startup at boot


### 2.2 Creating the Auto-Start Script
The configuration above specifies the script location as `/etc/start.local`. To place the script elsewhere, modify the corresponding path in the configuration file.

```plain
root@FCU2601:~# vi /etc/start.local
```

You can edit the script as needed. The example below waits 10 seconds and then saves the text "this just a test" to `/usr/local/text.log`.

```plain
#! /bin/bash
sleep 10
echo "this just a test" >> /usr/local/text.log
```

After saving the script, add execute permission:

```plain
root@FCU2601:~# chmod +x /etc/start.local
```


### 2.3 Enabling the Service at Boot
`systemd` reads configuration files under `/etc/systemd/system` by default and starts them at boot; files in this directory are symlinked to files under `/lib/systemd/system/`.

Run the following command to create the required symlink and enable auto-start:

```plain
root@FCU2601:~# systemctl enable start
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu2601/fcu2601-4-19-206-forlinx-desktop-20-04-creating-an-auto-start-script-en-root-en/d29_img001.png)

Save and reboot; the `start.local` script will then run at system startup.

```plain
root@FCU2601:~# sync
root@FCU2601:~# reboot
```


To disable auto-start for this service, use the following command:

```plain
root@FCU2601:~# systemctl disable start
```

## 3. Verification
The example auto-start script above saves test text to `/usr/local/text.log`; use `cat` to check whether the text exists.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/fcu2601/fcu2601-4-19-206-forlinx-desktop-20-04-creating-an-auto-start-script-en-root-en/d29_img002.png)

As shown, if the text is present, the auto-start script is working.

## 4. FAQ
### 4.1 Environment Variables Are Not Yet Configured
Because `systemd` controls auto-start services and no explicit startup order or dependencies are defined, the exact service order cannot be guaranteed. An auto-start service may run before some environment variables are configured, causing programs that depend on them to fail.

The `sleep 10` added to the auto-start script above is not strictly required, but it is recommended to keep this delay so other services have finished running and environment variables are configured.


### 4.2 The root User Environment Lacks Environment Variables
The auto-start script runs as `root`. Since the `root` environment differs from that of a regular user, a program may fail when run as `root`.

In this case, consider the following solutions:

#### 4.2.1 Switching to the `forlinx` User
Use the following format in the auto-start script to run a program as the `forlinx` user; the example launches Firefox as `forlinx`:

```plain
su - forlinx -c "firefox"
```

#### 4.2.2 Adding Environment Variables to the root Environment
You can manually add environment variables in the auto-start script. The following are common examples:

```plain
export XAUTHORITY=/home/forlinx/.Xauthority
export DISPLAY=:0.0
export QT_QPA_PLATFORM_PLUGIN_PATH=/usr/lib/aarch64-linux-gnu/qt5/plugins/platforms/
```
