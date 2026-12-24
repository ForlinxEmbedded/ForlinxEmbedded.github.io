# OK3568 4.19.206 Forlinx Desktop 20.04 Virtual Keyboard Does Not Appear

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 06/11/2025 | V1.0 | Initial release |


## Overview

The stock Ubuntu system has an issue: the on-screen keyboard does not pop up, and you cannot log in to the system or operate it using the touchscreen. If your application has high keyboard requirements, it is recommended to embed an on-screen keyboard in the application itself. This manual only covers part of the usage scenarios and is not a complete fix, since resolving the issue fully would require excessive effort.

This manual describes how to auto-start `onboard`, how to modify `onboard` settings, and how to add a button during the LightDM login phase to show `onboard`.

Currently tested and working in the system terminal and Firefox browser; Chromium and creating new files in the system file manager still show issues.

## Requirements

The customer requires an on-screen keyboard on the login screen and normal on-screen keyboard operation in the browser.

### 1. Issue Analysis

1. `onboard` is not configured to pop up automatically.
2. The `onboard` process does not start at boot; even with correct configuration, clicking an input field does not wake `onboard`.
3. During the LightDM phase, the auto-started `onboard` is overridden, or `onboard` blocks LightDM and causes a black screen.

### 2. Solution

#### 2.1 onboard Configuration

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-virtual-keyboard-does-not-appear-en/1762416078351_f703da49_eaf1_45d1_8db7_4b6ada66fbb9.png)

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-virtual-keyboard-does-not-appear-en/1762416108122_3d4d8154_07a5_4524_83ae_4b081efb6e03.png)

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-virtual-keyboard-does-not-appear-en/1762416154509_be601b89_6537_46c4_8b69_f218102b0dcc.png)

#### 2.2 Auto-Start at Boot

Because `onboard` is a graphical application, a desktop launcher is used to start it after the graphical environment is ready.

Create the file `autostart-onboard.desktop`:

```text
root@FCU2601:/etc/xdg/autostart# cat autostart-onboard.desktop
[Desktop Entry]
Type=Application
Name=Onboard Screen Keyboard
Exec=onboard
Comment=Automatic startup of Onboard
X-LXDE-Autostart-enabled=true
```text
An `onboard` icon in the lower-right corner after boot indicates that the configuration is correct.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-virtual-keyboard-does-not-appear-en/1762416027632_c585687e_dc33_4e97_8ebb_1b2097f9b925.png)

#### 2.3 Add an On-Screen Keyboard Button to LightDM

Edit `/etc/lightdm/lightdm-gtk-greeter.conf` and add the following two lines under the `[greeter]` section:

```text
[greeter]
a11y-onboard=true		# Added line
keyboard=onboard		# Added line
#background=
#user-background=
#theme-name=
#icon-theme-name=
#font-name=
#xft-antialias=
#xft-dpi=
#xft-hintstyle=
#xft-rgba=
#indicators=
#clock-format=
#keyboard=
#reader=
#position=
#screensaver-timeout=
```text
### Test

Reboot the system for the configuration to take effect. Click the button in the upper-right corner to show the on-screen keyboard.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-virtual-keyboard-does-not-appear-en/1762416359269_73f96119_0eab_4595_bb50_54f87f776347.png)
