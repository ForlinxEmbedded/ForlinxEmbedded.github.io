# OKT507 Boot Startup Settings (Forlinx Desktop Application Note)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKT507-C platforms running Forlinx Desktop 18.04. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 21/11/2022 | V1.0 | Initial Version |
| 27/02/2023 | V1.1 | Added methods for display and touch rotation in Ubuntu. |

## Overview

This document introduces boot startup configuration on the OKT507-C development board; users can refer to it for operation.

## I. Using `rc.local` to Start Programs at Boot

Ubuntu 18.04 and later removed the `rc.local` auto-start feature, so boot scripts can no longer be configured by editing `rc.local` as in Ubuntu 16. However, with the following steps, `rc.local` can be made to work again.

1. Create the `rc-local.service` file.

```text
sudo vim /etc/systemd/system/rc-local.service
```

2. Enter the following content in `rc-local.service`:

```text
[Unit]
Description=/etc/rc.local Compatibility
ConditionPathExists=/etc/rc.local

[Service]
Type=forking
ExecStart=/etc/rc.local start
TimeoutSec=0
StandardOutput=tty
RemainAfterExit=yes
SysVStartPriority=99

[Install]
WantedBy=multi-user.target
```

3. Modify the `rc.local` file and add the following content:

```text
sudo vim /etc/rc.local
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-boot-startup-settings/1719968494995_f98aa960_3fff_4b65_81ac_0945861147ec.png)

4. Add execute permission to `rc.local`:

```text
sudo chmod +x /etc/rc.local
```

5. Enable the service:

```text
sudo systemctl enable rc-local
```

6. Check the test result; the auto-start script successfully writes a log.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-boot-startup-settings/1719968495249_3ce38976_ccd2_4e28_a2f5_34b92f2c1219.png)

## II. Display and Touch Rotation

### 1. Display Rotation

(1) Add the `xorg.conf` file at the following path:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-boot-startup-settings/1719968495478_717f1b8e_bf63_489c_85d0_4c67a6bfc166.png)

(2) Edit the file content:

```text
Section "Device"
	Identifier  "Kernel Framebuffer Device"
	Driver      "fbdev"
	Option      "fbdev" "/dev/fb0"
	Option      "Rotate" "CW"
EndSection

Section "ServerFlags"
Option "BlankTime"  "0"
Option "StandbyTime"  "0"
Option "SuspendTime"  "0"
Option "OffTime"  "0"
EndSection
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-boot-startup-settings/1719968495688_bfff764e_46c1_4f4c_95dd_6ccefe538c73.png)

Rotation direction:

CW (rotate right 90 degrees)

UD (rotate 180 degrees)

### 2. Touch Rotation

(1) Modify the libinput configuration file.

Touch is managed by libinput; the configuration file is `/usr/share/X11/xorg.conf.d/40-libinput.conf`. Open the file, find the `libinput touchscreen catchall` section, and add the following content:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-boot-startup-settings/1719968495896_e87d7dab_0ce6_4233_ada6_0c241a04d005.png)

· Run `evtest` on the board; whichever `eventN` is reported for the touch node is the number to fill in the configuration file.

· Rotate 90 degrees clockwise: `"0 -1 1 1 0 0 0 0 1"`

Rotate 180 degrees clockwise: `"-1 0 1 0 -1 1 0 0 1"`

Rotate 270 degrees clockwise: `"0 1 0 -1 0 1 0 0 1"`

(2) Place it in the corresponding path.

Create `/etc/X11/xorg.conf.d/` on the board, copy `40-libinput.conf` into it, run `sync`, and reboot.
