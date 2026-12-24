# OK3588 5.10.209 Forlinx Desktop 22.04 Disabling GUI Auto-Login

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 08/07/2026 | V1.0 | Initial release |


## Overview

Disable GUI auto-login on OK3588 Forlinx Desktop 22.04.

## 1. Environment

OK3588 Forlinx Desktop 22.04 R4 and later use the GNOME desktop environment with GDM3 as the display manager (process `gdm3`). The auto-login configuration file is `/etc/gdm3/custom.conf`.

![GDM3 configuration file](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-209-forlinx-desktop-22-04-disabling-gui-auto-login-en/1783491533735_956b48f9_36d2_4592_b502_74db26cd0595.png)

## 2. Configuration Options

- `AutomaticLoginEnable`: controls whether the system automatically logs in directly to the specified user at boot, skipping the login screen.
- `TimedLoginEnable`: controls whether the login screen automatically logs in to the specified user after a timeout.

```text
root@ok3588:~# cat /etc/gdm3/custom.conf
# GDM configuration storage
#
# See /usr/share/gdm/gdm.schemas for a list of available options.

[daemon]
# Uncomment the line below to force the login screen to use Xorg
WaylandEnable=true

# Enabling automatic login
AutomaticLoginEnable = true
AutomaticLogin = forlinx

# Enabling timed login
TimedLoginEnable = true
TimedLogin = forlinx
TimedLoginDelay = 10

[security]

[xdmcp]

[chooser]

[debug]
# Uncomment the line below to turn on debugging
# More verbose logs
# Additionally lets the X server dump core if it crashes
#Enable=true
```text
Behavior by setting:

| AutomaticLoginEnable | TimedLoginEnable | Behavior |
| --- | --- | --- |
| false | false | Standard login screen; password must be entered manually |
| true | false | Direct auto-login; login screen is skipped |
| false | true | Login screen is shown; auto-login after timeout |
| true | true | `AutomaticLogin` takes priority; direct auto-login; `TimedLogin` has no effect |

When both are `true`, `AutomaticLoginEnable` has higher priority, so the system logs in directly without waiting on the login screen countdown.
