# OK3588 5.10.66 Forlinx Desktop 20.04 Disabling USB Auto-Mount

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 17/06/2025 | V1.0 | Initial release |


## Overview

This manual describes how to disable automatic USB drive mounting on OK3588 Ubuntu 20.04.

## Configuration Method

Edit `/lib/udev/rules.d/60-persistent-storage.rules` and comment out lines 8 and 9, i.e., the two `ACTION` lines. The file content is shown below:

```text
KERNEL!="sd*[0-9]|mmcblk[1-9]p*", GOTO="udisk_hotplug_end"
SUBSYSTEM!="block",GOTO="udisk_hotplug_end"
IMPORT{program}="/sbin/blkid -o udev -p %N"
ENV{ID_FS_TYPE}=="", GOTO="udisk_hotplug_end"
ENV{ID_FS_LABEL}!="", ENV{label_uuid_name}="%E{ID_FS_LABEL}"
ENV{ID_FS_LABEL}=="", ENV{label_uuid_name}="%E{ID_FS_UUID}"

ACTION=="add", RUN+="/etc/udev/scripts/mount.sh %k %E{label_uuid_name}"
ACTION=="remove",RUN+="/etc/udev/scripts/mount.sh %k %E{label_uuid_name}"

LABEL="udisk_hotplug_end"
```text
## Analysis

In Ubuntu 20.04, automatic USB drive mounting uses udev rules to monitor plug/unplug events and mount the drive. `/lib/udev/rules.d/60-persistent-storage.rules` is the udev rule configuration file that handles automatic mounting and unmounting of removable devices such as USB drives and SD cards, while keeping device names consistent across mounts.

The two commented-out lines run `/etc/udev/scripts/mount.sh` with two arguments when an `add` (insertion) or `remove` (removal) event occurs: `%k` is the kernel device name (for example, `sdb1`), and `%E{label_uuid_name}` is the value set in the previous step (the label or UUID). You can also replace the `RUN` command with your own script.

The `/etc/udev/scripts/mount.sh` script defines the `automount` and `rm_dir` functions, invoked according to the `ACTION`.

`automount` checks the base device name and identifiers such as LABEL and UUID obtained with `lsblk` to avoid mounting system disks, then creates a mount point directory named after the device (for example, `sdb1`) under `/run/media/` and mounts the device with `systemd-mount`, with special handling for FAT/VFAT formats.

`rm_dir` removes the created directory: it first checks whether the directory is empty after unmounting; if empty, it deletes the directory; if not empty (the user may have created files in the mount point), it only logs a message and keeps the directory.

Excerpt of `/etc/udev/scripts/mount.sh` from the system:

```text
#!/bin/bash
#
# Called from udev
#
# Attempt to mount any added block devices and umount any removed devices

MOUNT="/usr/bin/systemd-mount"
UMOUNT="/usr/bin/systemd-umount"

automount() {
        name="`basename "$DEVNAME"`"
         # Skip the partition which are already in /etc/fstab
        grep "^[[:space:]]*$DEVNAME" /etc/fstab && return
        for n in LABEL PARTLABEL UUID PARTUUID; do
                tmp="$(lsblk -o $n $DEVNAME
```text
