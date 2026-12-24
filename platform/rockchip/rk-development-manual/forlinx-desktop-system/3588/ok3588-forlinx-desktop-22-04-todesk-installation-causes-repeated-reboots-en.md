# OK3588 Forlinx Desktop 22.04 ToDesk Installation Causes Repeated Reboots

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 12/10/2026 | V1.0 | Initial release |


## Overview

After flashing the image provided by Forlinx to a customer carrier board and installing ToDesk for remote access, the board enters a repeated reboot loop.

## 1. Replacing GDM with LightDM

### 1.1 Configuration Method

Replace the default GNOME display manager `gdm3` with `lightdm`, a lighter-weight login manager:

```text
apt-get update
DEBIAN_FRONTEND=noninteractive apt-get install -y lightdm lightdm-gtk-greeter
echo /usr/sbin/lightdm > /etc/X11/default-display-manager
ln -sf /lib/systemd/system/lightdm.service /etc/systemd/system/display-manager.service
systemctl daemon-reload
systemctl disable gdm3
systemctl reset-failed lightdm
systemctl restart display-manager
```text
### 1.2 Verification After Reboot

```text
systemctl status display-manager --no-pager | head -6
```text
Expected output:

```text
● lightdm.service - Light Display Manager
     Loaded: loaded (/lib/systemd/system/lightdm.service; indirect; vendor preset: enabled)
     Active: active (running) since Mon 2026-10-12 14:41:37 CST; 23s ago
       Docs: man:lightdm(1)
    Process: 837 ExecStartPre=/bin/sh -c [ "$(basename $(cat /etc/X11/default-display-manager 2>/dev/null))" = "lightdm" ] (code=exited, status=0/SUCCESS)
   Main PID: 856 (lightdm)
```text
## 2. Disabling PageFlip

### 2.1 Reason

The crash occurs in `drmmode_sprite_do_set_cursor()` in `xorg-server` (dereferencing a null cursor pointer), and `drmmode_sprite_funcs`, which installs this buggy function, is only installed when PageFlip is enabled (`driver.c:1864`). After disabling PageFlip, this wrapper is not installed, so the crash path disappears while glamor GPU acceleration is unaffected.

### 2.2 Configuration Method

Edit `/etc/X11/xorg.conf.d/20-modesetting.conf`:

```text
Section "Device"
    Identifier  "Rockchip Graphics"
    Driver      "modesetting"

### Use Rockchip RGA 2D HW accel
#    Option      "AccelMethod"    "exa"

### Use GPU HW accel
    Option      "AccelMethod"    "glamor"

    Option      "DRI"            "2"

### Set to "always" to avoid tearing, could lead to up 50% performance loss
Option      "FlipFB"         "always"
Option      "PageFlip"       "false"   # Added line
### Limit flip rate and drop frames for "FlipFB" to reduce performance lost
#    Option      "MaxFlipRate"    "60"

    Option      "NoEDID"         "true"
    Option      "UseGammaLUT"    "true"
EndSection
```text
