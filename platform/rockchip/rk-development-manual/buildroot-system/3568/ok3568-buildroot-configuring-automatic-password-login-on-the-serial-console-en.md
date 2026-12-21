# OK3568 Buildroot Configuring Automatic Password Login on the Serial Console

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 11/08/2026 | V1.0 | Initial release |

## 1. Overview
This document applies to Forlinx OK3568 development boards and covers Linux 4.19, Linux 5.10, and Linux 6.1. It describes how to configure two serial login modes: automatic password-free root login and password login.

## 2. Source/Firmware Version Differences
No additional source download is needed; the configuration is performed directly in the root filesystem on the board. First determine the boot architecture of the current system:

1. Linux 4.19 and Linux 5.10 use BusyBox init, read `/etc/inittab`, and have no systemd service.
2. Linux 6.1 (Buildroot 2024.02) uses the systemd boot framework; `/etc/inittab` is not used, and the serial port is controlled by `serial-getty@ttyFIQ0.service`.

## 3. Configuration by Version
Common prerequisite: set the root login password.

```text
passwd root
```

Enter the new password twice as prompted. If no password is needed and only automatic login is used, skip this step.

### 3.1 Linux 4.19 (BusyBox init)
1. Modify `/etc/inittab`:

   ```text
   vi /etc/inittab
   ```

2. Select one of the two serial login modes:

   ```text
   # Startup the system
   ::sysinit:/bin/mount -t proc proc /proc
   ::sysinit:/bin/mount -o remount,rw /
   ::sysinit:/bin/mkdir -p /dev/pts
   ::sysinit:/bin/mkdir -p /dev/shm
   ::sysinit:/bin/mount -a 2>/dev/null
   ::sysinit:/bin/hostname -F /etc/hostname
   # now run any rc scripts
   ::respawn:-/bin/login    # password login; comment out to disable. Choose one of the two modes.
   #::respawn:-/bin/sh      # automatic login; comment out to disable. Choose one of the two modes.
   ::sysinit:/etc/init.d/rcS
   ```

   In the current configuration, line 10 is commented out and line 9 is active, so password login is enabled. To enable automatic login, comment out line 9 and uncomment line 10.

### 3.2 Linux 5.10 (BusyBox init)
Modify `/etc/inittab`.

1. Edit the configuration file:

   ```text
   vi /etc/inittab
   ```

2. Select one of the two serial login modes:

   ```text
   # /etc/inittab
   #
   # Copyright (C) 2001 Erik Andersen <andersen@codepoet.org>
   #
   # Note: BusyBox init doesn't support runlevels. The runlevels field is
   # completely ignored by BusyBox init. If you want runlevels, use
   # sysvinit.
   #
   # Format for each entry: <id>:<runlevels>:<action>:<process>
   #
   # id == tty to run on, or empty for /dev/console
   # runlevels == ignored
   # action == one of sysinit, respawn, askfirst, wait, and once
   # process == program to run
   # Startup the system
   ::sysinit:/bin/mount -t proc proc /proc
   ::sysinit:/bin/mount -o remount,rw /
   ::sysinit:/bin/mkdir -p /dev/pts /dev/shm
   ::sysinit:/bin/mount -a
   ::sysinit:/bin/mkdir -p /run/lock/subsys
   ::sysinit:/sbin/swapon -a
   null::sysinit:/bin/ln -sf /proc/self/fd /dev/fd
   null::sysinit:/bin/ln -sf /proc/self/fd/0 /dev/stdin
   null::sysinit:/bin/ln -sf /proc/self/fd/1 /dev/stdout
   null::sysinit:/bin/ln -sf /proc/self/fd/2 /dev/stderr
   ::sysinit:/bin/hostname -F /etc/hostname
   # now run any rc scripts
   ::sysinit:/etc/init.d/rcS
   # Put a getty on the serial port
   #console::respawn:/sbin/getty -L console 0 vt100 # GENERIC_SERIAL  # password login; choose one of the two modes
   console::respawn:/bin/login -f root  # automatic login; choose one of the two modes
   # Stuff to do for the 3-finger salute
   #::ctrlaltdel:/sbin/reboot
   # Stuff to do before rebooting
   ::shutdown:/etc/init.d/rcK
   ::shutdown:/sbin/swapoff -a
   ::shutdown:/bin/umount -a -r
   ```

   Change the highlighted lines as shown above to log in as root automatically at boot.

### 3.3 Linux 6.1 Buildroot 2024.02 (systemd)
This version does not recognize `/etc/inittab`. Serial login is managed by the systemd serial service, and the serial device node is `ttyFIQ0`.

#### Disabling Automatic Login and Enabling Password Login

```text
# Remove the automatic login parameter --autologin root from the service
sed -i 's/--autologin root //g' /usr/lib/systemd/system/serial-getty@.service
# Reload the systemd service configuration
systemctl daemon-reload
# Reboot to apply the change
reboot
```

#### Restoring Automatic root Login on the Serial Port

```text
# Add the automatic login parameter
sed -i 's/--keep-baud /--keep-baud --autologin root /g' /usr/lib/systemd/system/serial-getty@.service
# Reload the configuration
systemctl daemon-reload
# Reboot
reboot
```
