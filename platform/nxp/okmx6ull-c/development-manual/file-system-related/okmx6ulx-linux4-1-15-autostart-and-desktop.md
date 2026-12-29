# OKMX6ULx Linux 4.1.15 Auto-Start on Boot and Desktop Configuration

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Linux 4.1.15 operating system on the Forlinx OKMX6ULL platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 13/04/2021 | V1.0 | Initial Version |

## Overview

This document describes how to configure auto-start and desktop-related settings on the OKMX6ULL-S development board. Users can follow this document to perform the operations.

## 1. Auto-Starting a Qt Application

```text
root@fl-imx6ull:/# vi /etc/matchbox/session
```

Add your own application after `matchbox-desktop &`,

for example, the `ping` test program:

```text
/forlinx/qtbin/ping &
```

The `ping` test program starts automatically at boot.

If you comment out this line,

```text
# matchbox-desktop &

# matchbox-panel --titlebar --start-applets $START_APPLETS --end-applets $END_APPLETS &

```

the desktop is not launched and no title bar is displayed.

If you modify the `match-panel` options, the title bar contents change. For example, removing

```text
”END_APPLETS=clock,battery,$KEYBOARD_APPLET,systray,startup-notify,notify”
```

`clock` hides the time display.

For example:

```text
START_APPLETS=showdesktop,windowselector
END_APPLETS=battery,$KEYBOARD_APPLET,systray,startup-notify,notify
matchbox-panel --titlebar --start-applets $START_APPLETS --end-applets $END_APPLETS &
```

## 2. Auto-Start Scripts

The auto-start script of the OKMX6ULL-S / OKMX6ULL-C development board is `/etc/rc.local`, where you can add commands and services to run at boot.

For example, in the method for setting a static IP, add DNS to the auto-start script:

```text
root@fl-imx6ull:/# vi /etc/rc.local
```

Add DNS writing to the configuration file:

```text
echo "nameserver 8.8.8.8" > /etc/resolv.conf
```

as shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/file-system-related/okmx6ulx-linux4-1-15-autostart-and-desktop/1718855755814_4f81d081_8476_4bd7_9037_56fad6dfe3ce.png)

Restart the board and check `/etc/resolv.conf`; you can see that the `8.8.8.8` DNS server has been written to the file.

```text
root@fl-imx6ull:/# cat /etc/resolv.conf
nameserver 8.8.8.8
```

Users can add their own auto-start content as needed. Note that when starting an application automatically, append `&` to run it in the background; otherwise the application runs in the foreground and prevents reaching the user login prompt.

## 3. Modifying the Boot Animation

If you do not want to display the boot animation, edit `/etc/init.d/psplash.sh` and comment out the last line:

```text
#/usr/bin/psplash --angle $rotation &
```

1. Copy `psplash.tar.bz2` to the development environment and extract it.

2. Libraries that may need to be installed:

```text
sudo apt-get install build-essential libncurses5-dev
sudo apt-get install libtool
sudo apt-get install gettext
sudo apt-get install libglib2.0-dev
sudo apt-get install libgtk2.0-dev
```

3. Enter the source directory and create the progress bar and logo.

```text
./make-image-header.sh logo_bmw.png POKY
./make-image-header.sh logo.png BAR
```

4. Open `psplash.c`, comment out the original header file, and add a reference to the header file you generated.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/file-system-related/okmx6ulx-linux4-1-15-autostart-and-desktop/1718862508286_ddc90571_cc5d_44d6_84f2_16267fd6170e.png)

5. Configure the cross-compilation environment

```text
. /opt/fsl-imx-x11/4.1.15-2.0.0/environment-setup-cortexa7hf-neon-poky-linux-gnueabi
```

6. Run `make` to compile.

7. Copy the generated `psplash` and `psplash-write` files to `/usr/bin` in the factory file system of the development board.

In addition, to display in portrait orientation, perform the following steps:

The boot logo is displayed in portrait by rotating the image directly. In `psplash`, rotate both the original logo image and the progress bar image for portrait display, but the progress bar position is fixed.

Modify the relevant source files to adjust the boot animation accordingly.

Set the progress bar position, height, and width in the `psplash_draw_progress()` function in `psplash.c`.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/file-system-related/okmx6ulx-linux4-1-15-autostart-and-desktop/1718862508491_28879f14_6d03_4742_8db9_7e62c47fe8da.png)

Set the progress bar image position, height, and width in the `psplash_fb_draw_image()` function in `psplash.c`; comment out this part if no progress bar image is needed.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/file-system-related/okmx6ulx-linux4-1-15-autostart-and-desktop/1718862508724_44f6fd22_ff82_4681_809b_7513355c65d7.png)

## 4. Hiding the Mouse Cursor

```text
vi /etc/matchbox/session
```

Change the original `yes` to `no` as shown in the highlighted box to hide the mouse cursor.

To display the mouse cursor, change `no` back to `yes`.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/file-system-related/okmx6ulx-linux4-1-15-autostart-and-desktop/1718862586697_47fc563d_34a0_4b0c_83d8_cd6325ce6fa0.png)

## 5. Adding Desktop Applications

1. Folder settings are stored in `/usr/share/matchbox/vfolders`,

for example, `Forlinx.directory`.

```text
[Desktop Entry]
Name=Forlinx
Name[de]=Einstellungen
Comment=Forlinx test app
Comment[de]=Forlinx test app
Icon=mbfolder.png
Type=Directory
Match=Forlinx
```

The important attribute is `Match`, which determines which types of apps appear in this folder.

2. The display order of folders is defined in `/usr/share/matchbox/vfolders/Root.order`.

```text
Forlinx
Applications
Utilities
Games
Settings
All
```

3. Application settings:

Icon directory: `/usr/share/pixmaps`

Application settings: `/usr/share/applications`

Each application corresponds to a `.desktop` file; taking Ping as an example:

```text
[Desktop Entry]
Name=Qt5 Ping
Exec=/forlinx/qtbin/ping
Icon=ping-icon
Type=Application
Categories=Forlinx;
```

It specifies the icon, the location of the executable, and which desktop folder the application appears in.

## 6. Display and Touch Rotation

Take the factory 7-inch panel with 1024x600 resolution as an example; panels with other resolutions differ slightly but use a similar method.

Note: Calibrate the touch screen before rotating the touch input.

```text
root@fl-imx6ull:/# export DISPLAY=:0.0
root@fl-imx6ull:/# xinput list

⎡ Virtual core pointer                          id=2    [master pointer  (3)]
⎜   ↳ Virtual core XTEST pointer                id=4    [slave  pointer  (2)]
⎜   ↳ iMX6UL TouchScreen Controller             id=6    [slave  pointer  (2)]
⎜   ↳ goodix-ts                                 id=7    [slave  pointer  (2)]
⎣ Virtual core keyboard                         id=3    [master keyboard (2)]
↳ Virtual core XTEST keyboard               id=5    [slave  keyboard (3)]
```

Then start modifying the configuration file.

```text
root@fl-imx6ull:/# vi /etc/X11/xorg.conf
```

When the display and touch need to be rotated 180°, add the highlighted content below.

```text
    Identifier  "Kernel Framebuffer Device"
    Driver      "fbdev"
Option      "fbdev" "/dev/fb0"
Option      "Rotate" "UD"
EndSection
Section "ServerFlags"
    Option "BlankTime"  "0"
    Option "StandbyTime"  "0"
    Option "SuspendTime"  "0"
    Option "OffTime"  "0"
EndSection
Section "InputClass"
        Identifier      "calibration"
        MatchProduct    "iMX6UL TouchScreen Controller"
        Option  "SwapAxes"      "1"
EndSection
Section "InputClass"
        Identifier      "calibration"
        MatchProduct    "DIALOGUE INC PenMount USB"
        Option  "SwapAxes"      "0"
EndSection
Section "InputClass"
        Identifier      "calibration"
        MatchProduct            "goodix-ts"
        MatchDevicePath "/dev/input/event*"
        Option  "SwapAxes"      "0"
        Option  "InvertY"       "1"
EndSection
```

When the display and touch need to be rotated 90° clockwise, add the highlighted content below.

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
Section "InputClass"
        Identifier      "calibration"
        MatchProduct    "iMX6UL TouchScreen Controller"
        Option  "SwapAxes"      "1"
EndSection
Section "InputClass"
        Identifier      "calibration"
        MatchProduct    "DIALOGUE INC PenMount USB"
        Option  "SwapAxes"      "0"
EndSection
Section "InputClass"
        Identifier      "calibration"
        MatchProduct            "goodix-ts"
        MatchDevicePath "/dev/input/event*"
        Option  "SwapAxes"      "1"
EndSection
```

Section "Device"

When the display and touch need to be rotated 90° counterclockwise, add the highlighted content below.

```text
Section "Device"
    Identifier  "Kernel Framebuffer Device"
    Driver      "fbdev"
Option      "fbdev" "/dev/fb0"
Option      "Rotate" "CCW"
EndSection
Section "ServerFlags"
    Option "BlankTime"  "0"
    Option "StandbyTime"  "0"
    Option "SuspendTime"  "0"
    Option "OffTime"  "0"
EndSection
Section "InputClass"
        Identifier      "calibration"
        MatchProduct    "iMX6UL TouchScreen Controller"
        Option  "SwapAxes"      "1"
EndSection
Section "InputClass"
        Identifier      "calibration"
        MatchProduct    "DIALOGUE INC PenMount USB"
        Option  "SwapAxes"      "0"
EndSection
Section "InputClass"
        Identifier      "calibration"
        MatchProduct            "goodix-ts"
        MatchDevicePath "/dev/input/event*"
        Option  "SwapAxes"      "1"
        Option  "InvertY"        "1"
        Option  "InvertX"        "1"
EndSection
```

## 7. Creating a Boot Logo

4——480*272

5.6——600*480

7——800*480

8——800*600

10.4——800*600

Now take the 7-inch panel as an example.

1. First create `logo.jpg`. Note that its size must match the 7-inch panel (1024*600); otherwise the image position and display quality may be poor.

2. Download a graphics conversion tool on Ubuntu.

```text
#sudo apt-get install netpbm
```

Create a suitable image.

Create a working directory.

```text
#mkdir uboot-logo
#cd uboot-logo
```

Copy the image to the `uboot-logo` directory.

```text
#cp logo.jpg .
```

Write an image conversion script.

```text
#vi mkbmp.sh
```

Its content is as follows:

```text
#!/bin/sh
jpegtopnm $1 | ppmquant 31 | ppmtobmp -bpp 8 > $2
#chmod +x mkbmp.sh
```

Use the script to convert it into an image suitable for U-Boot.

```text
#./mkbmp.sh logo.jpg logo.bmp
```

You can see that `logo.bmp` has been generated.

The usable image is now ready.

Following the flashing procedure, rename the image to `logo.bmp` and flash it to the specified address on eMMC or NAND.

## 8. Auto-Logging In as root at Boot

```text
#!/bin/sh
/bin/login -f root
```

Save and exit, then grant execute permission to the script:

```text
chmod 777 login.sh
```

Add the following to the auto-start file (`/etc/rc.local`):

```text
/sbin/getty -n -l /home/root/login.sh 115200 ttymxc0
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/file-system-related/okmx6ulx-linux4-1-15-autostart-and-desktop/1722044668897_6278802b_63a9_41ec_a879_f801af136d26.png)

Save and exit, run `sync`, and reboot.
