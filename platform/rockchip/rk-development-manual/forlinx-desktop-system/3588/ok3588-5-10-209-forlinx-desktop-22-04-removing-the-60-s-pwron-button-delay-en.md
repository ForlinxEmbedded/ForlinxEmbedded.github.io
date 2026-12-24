# OK3588 5.10.209 Forlinx Desktop 22.04 Removing the 60 s PWRON Button Delay

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 12/01/2026 | V1.0 | Initial release |


## Overview

Remove the 60-second delay when pressing the PWRON button on OK3588 Forlinx Desktop 22.04.

## 1. Issue

With the factory image, pressing the PWRON button or clicking the power off button in the upper-right corner of the desktop produces a 60-second wait, as shown below. The cause is a confirmation dialog displayed by the GNOME desktop when logging out, rebooting, or shutting down. This document describes how to disable that confirmation dialog both on the board and in the source code.

![GNOME shutdown confirmation dialog](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-209-forlinx-desktop-22-04-removing-the-60-s-pwron-button-delay-en/1768185036025_8a05d94b_60c6_414d_a162_f78dd093689e.jpeg)

## 2. Modifying on the Board

Because the desktop is logged in as the `forlinx` account, run the following command as `forlinx`:

```text
forlinx@ok3588:~$ gsettings set org.gnome.SessionManager logout-prompt false
```text
## 3. Modifying in the Source Code

In the SDK's `ubuntu` directory:

```text
forlinx@ubuntu20:~/work/ubuntu-git/OK3588-linux-source/ubuntu$ mkdir rootfs/
forlinx@ubuntu20:~/work/ubuntu-git/OK3588-linux-source/ubuntu$ sudo mount jammy-rootfs.img rootfs/
forlinx@ubuntu20:~/work/ubuntu-git/OK3588-linux-source/ubuntu$ cd rootfs/
forlinx@ubuntu20:~/work/ubuntu-git/OK3588-linux-source/ubuntu$ sudo vi usr/share/glib-2.0/schemas/90-disable-logout.gschema.override
```text
Add the configuration:

```text
[org.gnome.SessionManager]
logout-prompt=false
```text
Compile the schema configuration:

```text
forlinx@ubuntu20:~/work/ubuntu-git/OK3588-linux-source/ubuntu$ cd usr/share/glib-2.0/schemas/
forlinx@ubuntu20:~/work/ubuntu-git/OK3588-linux-source/ubuntu/rootfs/usr/share/glib-2.0$ sudo glib-compile-schemas schemas/
# Return to the parent directory, unmount, and perform a full build
forlinx@ubuntu20:~/work/ubuntu-git/OK3588-linux-source/ubuntu$ sudo umount rootfs
```text
