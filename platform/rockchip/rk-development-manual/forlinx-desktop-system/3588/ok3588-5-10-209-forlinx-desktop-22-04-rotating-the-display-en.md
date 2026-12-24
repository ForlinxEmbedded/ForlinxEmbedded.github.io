# OK3588 5.10.209 Forlinx Desktop 22.04 Rotating the Display

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/10/2025 | V1.0 | Initial release |


## Overview

This manual addresses rotating the display orientation in the Forlinx Desktop 22.04 file system on the OK3588 development board.

## 1. Rotating via the Settings Application

### 1.1 Desktop Rotation

After booting into the desktop, open the **Settings** toolbox:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-209-forlinx-desktop-22-04-rotating-the-display-en/1761352796568_24965692_2990_42af_b9fd_e7a4266c4886.png)

Select **Displays**, choose the desired orientation under **Orientation** (default: Landscape), and click **Apply**:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-209-forlinx-desktop-22-04-rotating-the-display-en/1761352950105_987180a8_3226_4575_9297_955b88a8a144.png)

After rotation succeeds, select **Keep Changes** in the pop-up window; otherwise the setting reverts automatically after 20 seconds.

### 1.2 Packaging the Change into update.img

The GNOME desktop runs under a standard user account, and the default auto-login user at desktop startup is `forlinx`. Therefore, after modifying the GNOME desktop settings, archive `/home/forlinx/` from the root file system, replace the same path in the source file system, and rebuild `update.img` for flashing.

The GDM configuration confirms automatic login as `forlinx`:

```text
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
```text
tar -cvf forlinx.tar /home/forlinx/
```text
The file system in the source is at `SDK/ubuntu/rootfs.img`. Mount it, extract `forlinx.tar` into the corresponding path, unmount it, and rebuild `update.img` as described in the user compilation manual.

In the source, enter `SDK/ubuntu/` and copy `forlinx.tar` there:

```text
mkdir target
```text
```text
sudo mount rootfs.img target/
```text
```text
sudo rm -rf target/home/forlinx/
sudo tar xvf forlinx.tar -C target/home/
```text
```text
sudo umount target
```text
## 2. Rotating with xrandr

**Note:** This method applies only to the X11 display framework.

### 2.1 Display Framework

OK3588 Forlinx Desktop 22.04 supports two display frameworks, Wayland and X11, selected according to the number of VPs enabled during U-Boot display selection. When only one VP is enabled, the Wayland framework is used; when multiple VPs are enabled, X11 is used. You can check the current framework in **Settings → About → Windowing System**:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-209-forlinx-desktop-22-04-rotating-the-display-en/1761283311952_90c52d10_2bd8_4d4b_b750_20351e2617c4.png)

You can also set `WaylandEnable=false` in the GDM configuration so that a single display uses X11 after restarting GDM:

```text
[daemon]
# Uncomment the line below to force the login screen to use Xorg
WaylandEnable=false
```text
```text
systemctl restart gdm3
```text
Before using `xrandr`, confirm that the display framework is X11.

Because the `/tmp/.X11-unix/X0` socket is accessible only to the currently logged-in user by default, run commands from a desktop terminal; if using the debug serial port, log in as `forlinx` first:

```text
export DISPLAY=:0
```text
```text
forlinx@ok3588:~$ xrandr
Screen 0: minimum 320 x 200, current 1024 x 600, maximum 16384 x 16384
DSI-1 connected primary 1024x600+0+0 (normal left inverted right x axis y axis) 0mm x 0mm
   1024x600      56.06*+
```text
### 2.2 Temporarily Allowing root to Access X11

If logged in as `root`, connecting to the display is denied:

```text
root@ok3588:~# export DISPLAY=:0
root@ok3588:~# xrandr
Authorization required, but no authorization protocol specified
Can't open display :0
```text
To temporarily grant `root` access to X11, run the following before `xrandr` (this temporary authorization is cleared on the next reboot):

```text
sudo -u forlinx xhost +si:localuser:root
```text
```text
root@ok3588:~# export DISPLAY=:0
root@ok3588:~# sudo -u forlinx xhost +si:localuser:root
localuser:root being added to access control list
root@ok3588:~# xrandr
Screen 0: minimum 320 x 200, current 1024 x 600, maximum 16384 x 16384
HDMI-1 disconnected (normal left inverted right x axis y axis)
DSI-1 connected primary 1024x600+0+0 (normal left inverted right x axis y axis) 0mm x 0mm
   1024x600      56.06*+
```text
To perform this automatically at boot, add a `.desktop` configuration:

```text
[Desktop Entry]
Type=Application
Name=Allow root X access
Exec=/usr/bin/xhost +si:localuser:root
X-GNOME-Autostart-enabled=true
```text
### 2.3 Rotation Commands

After configuring the environment, `xrandr` shows the display interfaces available on virtual desktop 0, depending on the VPs configured during U-Boot display selection:

```text
---------------------------------------------
0:Exit to console
1:Reboot
2:Display type
---------------------------------------------
Writing to mmc(0)... done
Writing to mmc(0)... done
---------------------------------------------
hdmi0 and edp0 share same port, only one can be used.
hdmi1 and edp1 share same port, only one can be used.
only four VPs internally, so up to four interfaces can be activated
hdmi edp dp can only be displayed on VP0 or VP1 or VP2.
dsi0 dsi1 can only be displayed on VP2 or  VP3.
rgb can only be displayed on VP3.

Select  display
  0:Exit
  1: hdmi0 => VP0
  2: hdmi1 =>
  3: edp0  =>
  4: edp1  =>
  5: dp0   =>
  6: dp1   => VP1
  7: mipi0 => VP2
  8: mipi1 => VP3
  9: rgb   =>
  a: primary display  => MIPI0
  b: primary display resolution => 1920x1080p60
  c: display type => <NULL>
```text
```text
forlinx@ok3588:~$ export DISPLAY=:0
forlinx@ok3588:~$ xrandr
Screen 0: minimum 320 x 200, current 2048 x 600, maximum 16384 x 16384
HDMI-1 disconnected (normal left inverted right x axis y axis)
DSI-1 connected primary 1024x600+0+0 (normal left inverted right x axis y axis) 0mm x 0mm
   1024x600      56.06*+
DSI-2 connected 1024x600+1024+0 (normal left inverted right x axis y axis) 0mm x 0mm
   1024x600      56.06*+
DP-1 disconnected (normal left inverted right x axis y axis)
```text
Note that MIPI interfaces always report `connected`, whether or not a panel is attached, because MIPI timing parameters are initialized in the device tree and MIPI signals are output by default. HDMI and DP report `connected` only when a real display is attached, the hot-plug detect pin detects it, and EDID is read correctly.

```text
forlinx@ok3588:~$ export DISPLAY=:0
forlinx@ok3588:~$ xrandr
Screen 0: minimum 320 x 200, current 3968 x 1080, maximum 16384 x 16384
HDMI-1 connected primary 1920x1080+0+0 (normal left inverted right x axis y axis) 476mm x 302mm
   1920x1080i    60.00*
   1280x720      60.00
   1440x480i     59.94
   800x600       75.00    56.25
   720x480       59.94
DSI-1 connected 1024x600+1920+0 (normal left inverted right x axis y axis) 0mm x 0mm
   1024x600      56.06*+
DSI-2 connected 1024x600+2944+0 (normal left inverted right x axis y axis) 0mm x 0mm
   1024x600      56.06*+
DP-1 disconnected (normal left inverted right x axis y axis)
```text
Based on the `xrandr` output, rotate the target display:

```text
xrandr --output DSI-1 --rotate left
```text
```text
xrandr --output HDMI-1 --rotate right
```text
The entire operation can also be performed with a single command:

```text
sudo -u forlinx DISPLAY=:0 xrandr --output DSI-1 --rotate left
```text
To rotate automatically at boot, add a `.desktop` configuration:

```text
[Desktop Entry]
Name=Rotation
Type=Application
Exec=sudo -u forlinx DISPLAY=:0 xrandr --output DSI-1 --rotate left
```text
To include this in `update.img`, mount the file system from the source and add the configuration there.
