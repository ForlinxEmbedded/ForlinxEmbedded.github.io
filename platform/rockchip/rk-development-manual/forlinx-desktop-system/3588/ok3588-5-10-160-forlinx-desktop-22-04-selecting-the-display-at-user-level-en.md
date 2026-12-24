# OK3588 5.10.160 Forlinx Desktop 22.04 Selecting the Display at User Level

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

User-level display selection on OK3588 5.10.160 Forlinx Desktop 22.04.

**Development board:** OK3588

**System version:** Ubuntu 22.04 R3

**Customer requirement:** Configure display selection at user level. In Linux 5.10.66 + Qt 5.15.2, the Qt program `ubootmenu` can be used; it calls `/usr/sbin/fw_setenv`.

### 1. Deploy ubootmenu

Copy the `ubootmenu` folder to the Ubuntu 22.04 file system and run `qmake` to generate the Makefile:

```text
root@ok3588:/ubootmenu# ls
main.cpp  mainwindow.cpp  mainwindow.h  mainwindow.ui  Makefile  ubootmenu.pro
root@ok3588:/ubootmenu# make
make: Warning: File 'ubootmenu.pro' has modification time 2821752 s in the future
/usr/lib/qt5/bin/qmake -o Makefile ubootmenu.pro
Project MESSAGE: This project is using private headers and will therefore be tied to this specific Qt module build version.
Project MESSAGE: Running this project against other versions of the Qt modules may crash at any arbitrary point.
Project MESSAGE: This is not a bug, but a result of using Qt internals. You have been warned!
```text
This warning is caused by an incorrect system time. Correct the time with the `date` command and run `make` again.

### 2. Copy fw_setenv and fw_printenv

Because the command-line and graphical environments have different settings, run the program from the graphical desktop on the board:

```text
forlinx@ok3588:/ubootmenu$ ./fltest_qt_ubootmenu
sh: 1 : /usr/sbin/fw_setenv: Permission denied
```text
Copy `/usr/sbin/fw_setenv` and `fw_printenv` from the Linux system into `/usr/sbin/` on Ubuntu, then grant permissions:

```text
chmod 777 /usr/sbin/fw_setenv
chmod 777 /usr/sbin/fw_printenv
```text
```text
forlinx@ok3588:/ubootmenu$ ./fltest_qt_ubootmenu
vp0_index: 6 vp1_index: 6 vp2_index: 8 vp3_index: 3
Cannot parse config file '/etc/fw_env.config': No such file or directory
Error: environment not initialized
Cannot parse config file '/etc/fw_env.config': No such file or directory
Error: environment not initialized
```text
Copy `fw_env.config` from the Linux system into `/etc/` on Ubuntu 22.04.

Check the `fw_env.config` file from the Linux system:

```text
root@ok3588:/etc# cat fw_env.config
# Configuration file for fw_(printenv/setenv) utility.
# Up to two entries are valid, in this case the redundant
# environment sector is assumed present.
# Notice, that the "Number of sectors" is not required on NOR and SPI-dataflash.
# Futhermore, if the Flash sector size is omitted, this value is assumed to
# be the same as the Environment size, which is valid for NOR and SPI-dataflash
# Device offset must be prefixed with 0x to be parsed as a hexadecimal value.

# NOR example
# MTD device name       Device offset   Env. size       Flash sector size       Number of sectors
/dev/mmcblk0            0x3f8000                0x8000
```text
Run the program again:

```text
forlinx@ok3588:/ubootmenu$ ./fltest_qt_ubootmenu
vp0_index: 6 vp1_index: 6 vp2_index: 8 vp3_index: 3
Cannot open /dev/mmcblk0:Permission denied
Error:environment not initialized
Cannot open /dev/mmcblk0:Permission denied
Error:environment not initialized
```text
A permission error appears at this point; switch to the `root` user to configure successfully.

After that, run the program, select the display, and exit. Reboot the development board and the new display configuration takes effect.
