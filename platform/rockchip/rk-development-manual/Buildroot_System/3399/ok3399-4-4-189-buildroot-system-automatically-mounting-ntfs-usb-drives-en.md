# OK3399 4.4.189 Buildroot System Automatically Mounting NTFS USB Drives

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 21/02/2025 | V1.0 | Initial release |

## Background

On the OK3399 development board, USB drives are mounted automatically by udev. When udev detects a USB drive, it calls the `mount.sh` script to mount the device. However, this script uses the `mount` command directly, so an NTFS-formatted USB drive is mounted read-only. This document modifies the mount script to detect the filesystem type of the USB drive and use `ntfs-3g` when the drive is formatted as NTFS.

## 1. Add ntfs-3g Support to the Development Board

The latest OK3399 image already includes the `ntfs-3g` utility.

![ntfs-3g utility present in the image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3399/ok3399-4-4-189-buildroot-system-automatically-mounting-ntfs-usb-drives-en/1740118311537_38dbacdb_a2b1_48fc_9038_2b10f5ee8afd.png)

If it is missing on your board, add it in Buildroot yourself.

![Adding ntfs-3g in Buildroot menuconfig](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3399/ok3399-4-4-189-buildroot-system-automatically-mounting-ntfs-usb-drives-en/1740118446163_97f35df8_472d_484a_b097_41e20f15907e.png)

## 2. Modify the mount.sh Script

Check the udev rules:

```text
[root@rk3399:/]# vi /etc/udev/rules.d/automount.rules
```

As shown, when a block device is added, the script `/etc/udev/scripts/mount.sh` is executed.

![udev automount rule](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3399/ok3399-4-4-189-buildroot-system-automatically-mounting-ntfs-usb-drives-en/1740119715259_7107c20b_0714_4394_be34_477f30cc58c8.png)

The key change to the script is a check for whether the USB drive is formatted as NTFS. This script is provided as a reference only; you can run the following command manually and adapt the detection logic as needed:

```text
blkid -s TYPE -o value /dev/sda1  | awk '{print $4}'|tr -d 'TYPE=""'
```

![Filesystem type detection output](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3399/ok3399-4-4-189-buildroot-system-automatically-mounting-ntfs-usb-drives-en/1740120159965_2c80a2ba_4310_48b7_af33_fd3ef5146147.png)

Replace `/etc/udev/scripts/mount.sh` with the `mount.sh` file from the attachment:

```text
#!/bin/sh
#
# Called from udev
#
# Attempt to mount any added block devices and umount any removed devices

MOUNT="/bin/mount"
PMOUNT="/usr/bin/pmount"
UMOUNT="/bin/umount"

# Check mount blacklist
for line in `grep -v ^# /etc/udev/mount.blacklist`
do
    if [ ` expr match "$DEVNAME" "$line" ` -gt 0 ]; then
        logger "udev/mount.sh" "[$DEVNAME] is blacklisted, ignoring"
        exit 0
    fi
done

automount() {
    name="`basename "$DEVNAME"`"
    ! test -d "/media/$name" && mkdir -p "/media/$name"

    # Detect filesystem type
    fs_type=$(blkid -s TYPE -o value /dev/sda1  | awk '{print $4}'|tr -d 'TYPE=""')

    # Select appropriate mount command
    if [ "$fs_type" = "ntfs" ]; then
        if command -v ntfs-3g >/dev/null; then
            MOUNT_CMD="ntfs-3g"
        else
            logger "mount.sh/automount" "ntfs-3g not found, using fallback mount"
            MOUNT_CMD="$MOUNT -t ntfs"
        fi
    else
        MOUNT_CMD="$MOUNT -t auto"
    fi

    # Execute mount command
    if ! $MOUNT_CMD "$DEVNAME" "/media/$name"; then
        rm_dir "/media/$name"
    else
        logger "mount.sh/automount" "Mounted $DEVNAME ($fs_type) at /media/$name"
        touch "/tmp/.automount-$name"
    fi
}

rm_dir() {
    if [ "`find "$1" | wc -l | tr -d " "`" -lt 2 ] && [ -d "$1" ]; then
        ! test -z "$1" && rm -r "$1"
    else
        logger "mount.sh/automount" "Preserving populated directory [$1]"
    fi
}

if [ "$ACTION" = "add" ] && [ -n "$DEVNAME" ]; then
    # First try normal mounts
    if [ -x "$PMOUNT" ]; then
        $PMOUNT "$DEVNAME" 2>/dev/null
    elif [ -x "$MOUNT" ]; then
        $MOUNT "$DEVNAME" 2>/dev/null
    fi

    # Fallback to automount if not mounted
    grep -q "^$DEVNAME " /proc/mounts || automount
fi

if [ "$ACTION" = "remove" ] && [ -x "$UMOUNT" ] && [ -n "$DEVNAME" ]; then
    # Unmount all instances
    for mnt in `grep "$DEVNAME" /proc/mounts | cut -d ' ' -f 2`; do
        $UMOUNT "$mnt"
    done

    # Clean mountpoint
    name="`basename "$DEVNAME"`"
    test -e "/tmp/.automount-$name" && rm_dir "/media/$name"
fi
```

[mount.sh](https://forlinx-book.yuque.com/attachments/yuque/0/2025/sh/46863139/1740120339742-85007870-d0e2-41f7-8d1f-613c0bee504b.sh)
