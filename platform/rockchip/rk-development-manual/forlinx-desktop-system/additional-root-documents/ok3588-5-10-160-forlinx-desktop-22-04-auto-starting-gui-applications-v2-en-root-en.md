# OK3588 5.10.160 Forlinx Desktop 22.04 Auto starting gui applications

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 22/09/2025 | V1.0 | Initial release |


## Overview

Auto-starting GUI applications on OK3588 5.10.160 Forlinx Desktop 22.04.

## 1. Using rc-local.service to Auto-Start GUI Applications

An Ubuntu auto-start service file has three sections:

1. `[Unit]`: startup order and dependencies
2. `[Service]`: startup behavior, how to start, and the service type
3. `[Install]`: how the configuration is installed, i.e., how to enable it at boot

Complete `/lib/systemd/system/rc-local.service` by adding the `[Install]` section shown below:

```text
[Unit]
Description=/etc/rc.local Compatibility
Documentation=man:systemd-rc-local-generator(8)
ConditionFileIsExecutable=/etc/rc.local
After=network.target
[Service]
Type=forking
ExecStart=/etc/rc.local start
TimeoutSec=0
RemainAfterExit=yes
GuessMainPID=no
[Install]
WantedBy=multi-user.target
Alias=rc-local.service
```
Since `ExecStart=/etc/rc.local start` runs `/etc/rc.local` at startup, edit that file as follows:

```text
#!/bin/sh -e
#
# rc.local
#
# This script is executed at the end of each multiuser runlevel.
# Make sure that the script will "exit 0" on success or any other
# value on error.
#
# In order to enable or disable this script just change the execution
# bits.
#
# By default this script does nothing.

sudo -u forlinx /home/forlinx/test.sh &

exit 0
```
The `test.sh` script launched at the end contains:

```text
#!/bin/bash

sleep 16

export DISPLAY=:0.0
fltest_qt_4g &
```
`sleep 16` is required because `rc.local` runs early in the boot sequence; without the delay, launching a GUI application fails because the desktop components are not yet ready. On OK3588, entering the desktop normally takes about 14 seconds, so the application is launched after a 16-second delay.

Run `sync`, then reboot to verify auto-start:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-160-forlinx-desktop-22-04-auto-starting-gui-applications-v2-en-root-en/1730198470293_9cd66ab7_0172_4b27_b28a_bb43afce2198.png)

## 2. Using the GUI Startup Application Configuration

The `gnome-session-properties` command opens the startup application configuration window, where you can add your own application or script. The following uses `fltest_qt_4g` as an example.

### Run from the Debug Serial Console

```text
forlinx@ok3588:~$ export DISPLAY=:0.0
forlinx@ok3588:~$ gnome-session-properties
```
The following window appears on the board:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-160-forlinx-desktop-22-04-auto-starting-gui-applications-v2-en-root-en/1730198077541_3fe23078_d716_482f_9a76_0ff5e31a7661.png)

Select **Add** to add your own startup script.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-160-forlinx-desktop-22-04-auto-starting-gui-applications-v2-en-root-en/1730198223232_26b9f6d1_a453_4c0e_9ffd_12349dddcb30.png)

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-160-forlinx-desktop-22-04-auto-starting-gui-applications-v2-en-root-en/1730198250739_b1e4b498_4c69_45ae_ba12_c107369e253b.png)

Save and exit as prompted. The `test.sh` script added here contains:

```text
#!/bin/bash

export DISPLAY=:0.0
fltest_qt_4g &
```
Grant executable permission to the script: `chmod +x /home/forlinx/test.sh`.

Run `sync`, then reboot to verify auto-start:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-160-forlinx-desktop-22-04-auto-starting-gui-applications-v2-en-root-en/1730198470293_9cd66ab7_0172_4b27_b28a_bb43afce2198.png)

## Tips

### Auto-Starting a Dial-Up Script (Non-GUI Application/Script)

[OK3568 4.19.206 Forlinx Desktop 20.04 EM05-CE Auto Dial-Up via rc-local.service](https://forlinx-book.yuque.com/rh74yu/rkword/qpx36f8fm8tfuxli)

### Hiding the Dock When Running an Application

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-160-forlinx-desktop-22-04-auto-starting-gui-applications-v2-en-root-en/1730268338621_4a9ff69b_a0ab_43a0_9d37_d8c3ce669e9d.png)

Enable **Auto-hide the dock** in System Settings; the dock then hides when running Qt or other applications:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-160-forlinx-desktop-22-04-auto-starting-gui-applications-v2-en-root-en/1730268302029_a74774c7_4fca_44ea_8df3_71af7f1abc15.png)
