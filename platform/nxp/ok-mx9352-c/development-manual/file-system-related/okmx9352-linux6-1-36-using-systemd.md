# OKMX9352 Linux 6.1.36 Using systemd

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Linux 6.1.36 operating system on the Forlinx OKMX93xx series platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 10/08/2024 | V1.0 | Initial Version |

## Overview

This document describes how to use systemd to manage auto-start services on the OKMX93xx series development board.

> **Note:** Please refer to [Kernel and Device Tree Modification](../kernel-device-tree/okmx9352-linux6-1-36-kernel-and-device-tree-modification.md) to confirm which device tree you are using.

## 1. Check System Boot Time

```plain
root@ok-mx93:~# systemd-analyze
Startup finished in 2.616s (kernel) + 9.304s (userspace) = 11.920s
graphical.target reached after 8.856s in userspace.
```

As shown above, system startup takes about 12 seconds.

## 2. Check the Startup Time of Each Service

```plain
root@ok-mx93:~# systemd-analyze blame
4.500s dev-mmcblk0p2.device
2.775s weston.service
1.711s systemd-random-seed.service
 782ms systemd-udev-trigger.service
 654ms user@0.service
 623ms dev-hugepages.mount
 616ms dev-mqueue.mount
 613ms systemd-logind.service
 604ms sys-kernel-debug.mount
 599ms dbus.service
 589ms bluetooth.service
 574ms tmp.mount
 564ms kmod-static-nodes.service
 563ms ofono.service
 553ms modprobe@configfs.service
 533ms modprobe@drm.service
 526ms systemd-networkd.service
 525ms modprobe@fuse.service
 453ms systemd-timesyncd.service
 420ms lighttpd.service
 408ms systemd-update-utmp-runlevel.service
 403ms systemd-modules-load.service
 385ms connman.service
 383ms rc.local.service
 362ms systemd-network-generator.service
 333ms iptables.service
 332ms systemd-remount-fs.service
 319ms ip6tables.service
 316ms systemd-userdbd.service
 314ms rpcbind.service
 290ms systemd-journald.service
 275ms sshdgenkeys.service
 272ms systemd-vconsole-setup.service
 248ms avahi-daemon.service
 247ms ntpd.service
 242ms systemd-fsck@dev-mmcblk0p1.service
 211ms wpa_supplicant.service
 196ms systemd-udevd.service
 193ms alsa-restore.service
 155ms rc-local.service
 142ms systemd-backlight@backlight:display_backlight.service
 139ms psplash-quit.service
 126ms systemd-user-sessions.service
 124ms run-media-Boot\x2dmmcblk0p1.mount
 112ms sys-kernel-config.mount
 111ms sys-fs-fuse-connections.mount
 110ms systemd-tmpfiles-setup-dev.service
 105ms systemd-journal-flush.service
 105ms systemd-sysctl.service
  97ms systemd-tmpfiles-setup.service
  82ms sshd.socket
  80ms weston.socket
  79ms user-runtime-dir@0.service
  76ms console-kit-log-system-start.service
  75ms systemd-update-utmp.service
  75ms psplash-start.service
  55ms var-volatile.mount
```

Some of these services are essential for system startup, while others are unnecessary and can be disabled.

## 3. Disabling Services

> **Note:** Disabling `weston` requires disabling `matrix` as well.

```plain
root@ok-mx93:~# systemctl disable weston
Removed "/etc/systemd/system/graphical.target.wants/weston.service".
......
root@ok-mx93:~# systemctl disable matrix
......
root@ok-mx93:~# systemctl disable bluetooth
Synchronizing state of bluetooth.service with SysV service script with /lib/systemd/systemd-sysv-install.
```

## 4. Applying Changes in Bulk

The method above requires disabling services after each system boots, which is inconvenient for bulk modification. For bulk changes, modify the root file system directly in the SDK, repackage it, and re-flash.

The root file system in the SDK is located at:

`OKMX93-linux-sdk/OKMX93-linux-fs/rootfs`

Services started by systemd have corresponding symbolic links under `/etc`, as shown below:

```plain
root@ok-mx93:~# ls /etc/systemd/system/
banner.service                             local-fs.target.wants
basic.target.wants                         modutils.service
bluetooth.target.wants                     mountall.service
bootmisc.service                           mountnfs.service
checkfs.service                            multi-user.target.wants
checkroot.service                          networking.service
ctrl-alt-del.target                        network-online.target.wants
dbus-1.service                             network.target.wants
dbus-org.bluez.service                     nfscommon.service
dbus-org.freedesktop.Avahi.service         nfsserver.service
dbus-org.freedesktop.network1.service      nvm_daemon.service
dbus-org.freedesktop.resolve1.service      populate-volatile.service
dbus-org.freedesktop.timesync1.service     read-only-rootfs-hook.service
dbus-org.neard.service                     rmnologin.service
default.target                             sockets.target.wants
default.target.wants                       sysfs.service
devpts.service                             sysinit.target.wants
dmesg.service                              syslog.service
getty.target.wants                         systemd-journald.service.wants
graphical.target.wants                     systemd-random-seed.service.wants
hostname.service                           timers.target.wants
hwclock.service                            urandom.service
```

You can delete these symbolic links in the SDK package and then repackage the root file system:

```plain
$ cd OKMX93-linux-sdk/
$ rm OKMX93-linux-fs/rootfs/etc/systemd/system/graphical.target.wants/weston.service
$ rm OKMX93-linux-fs/rootfs/etc/systemd/system/multi-user.target.wants/matrix.service
```

Similarly, to enable a service, create a symbolic link in the same way:

```plain
$ ln -s /lib/systemd/system/matrix.service OKMX93-linux-fs/rootfs/etc/systemd/system/multi-user.target.wants/matrix.service
```

Repackage the root file system:

```plain
$ ./build.sh mkfs
```
