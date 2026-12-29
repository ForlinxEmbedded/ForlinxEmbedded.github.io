# OKMX6ULx Linux 4.1.15 Adding exFAT and NTFS USB Flash Drive Support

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
| 20/02/2022 | V1.0 | Initial Version |
| 30/11/2022 | V1.1 | Added two archive packages required by the document |

## Overview

This document describes how to add exFAT and NTFS USB flash drive support on the OKMX6ULL-S development board. Users can follow this document to perform the operations.

## 1. Adding exFAT Support

Note: The method below uses Linux 3.14.38 as an example; Linux 4.1.15 is similar.

The kernel needs exFAT source support. Extract `exfat.zip` from the Application Note into the kernel source `/fs` directory.
Modify `fs/Kconfig` and add `source "fs/exfat/Kconfig"` under `source "fs/fat/Kconfig"`.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/file-system-related/okmx6ulx-linux4-1-15-exfat-ntfs-usb-support/1718864585375_73cf2080_c708_4d6f_acb2_c0d9bd65c619.png)

Modify `fs/Makefile` and add `obj-$(CONFIG_EXFAT_FS) += exfat/` under `obj-$(CONFIG_FAT_FS) += fat/`.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/file-system-related/okmx6ulx-linux4-1-15-exfat-ntfs-usb-support/1718864585580_9e6786ab_a7d6_4ef7_b940_63ca998a8d25.png)

Then run `make menuconfig` in the root directory of the Linux kernel source to configure the exFAT options:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/file-system-related/okmx6ulx-linux4-1-15-exfat-ntfs-usb-support/1718864587979_e702cdc7_b85b_4120_9608_1578f16c5bf1.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/file-system-related/okmx6ulx-linux4-1-15-exfat-ntfs-usb-support/1718864588297_5f959348_03ea_46ab_a3d8_9c2848290f0a.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/file-system-related/okmx6ulx-linux4-1-15-exfat-ntfs-usb-support/1718864588535_769e75b7_d548_4115_960a_39ee3a03c12b.png)

   Note: NTFS is also enabled here.

Save and exit after modification.

```text
make zImage
```

Compile the kernel to obtain the `zImage` image and flash it to the board. Then insert an exFAT USB flash drive.

It is mounted automatically.

```text
mount –t exfat /dev/sda1 /media/sda1
```

## 2. Adding NTFS Support

Because the Linux kernel considers writing to NTFS unsafe, cross-compile the `ntfs-3g` tool to read and write NTFS USB flash drives.
Extract `ntfs-3g_ntfsprogs-2021.8.22.tgz` in the development environment.

Generate the Makefile for Linux 3.14.38:

```text
# mkdir /home/ ntfs-3g_ntfsprogs-2021.8.22/usr

#./configure	CC=arm-none-linux-gnueabi-gcc	-host=arm-linux --prefix=/home/ntfs-3g_ntfsprogs-2021.8.22/usr --exec-prefix=/home/ntfs-3g_ntfsprogs-2021.8.22/usr
```

Generate the Makefile for Linux 4.1.15:

```text
# mkdir /home/ ntfs-3g_ntfsprogs-2021.8.22/usr

# . /opt/fsl-imx-x11/4.1.15-2.0.0/environment-setup-cortexa7hf-neon-poky-linux-gnueabi

#./configure -host=arm-linux --prefix=/home/ntfs-3g_ntfsprogs-2021.8.22/usr --exec-prefix=/home/ntfs-3g_ntfsprogs-2021.8.22/usr
```

Note: Set the directory after `--prefix` according to your own path.

After generating the Makefile:

```text
# make

# make install

```

`bin` and `lib` folders are generated under `/home/ntfs-3g_ntfsprogs-2021.8.22/usr/`. Copy `bin/ntfs-3g` and `/lib` to the board.

First package `/home/ntfs-3g_ntfsprogs-2021.8.22/usr/lib`:

```text
# cd /home/ntfs-3g_ntfsprogs-2021.8.22/usr/lib

# tar cvzf lib.tar.bz2 ./*

```

Then extract it into `/lib` on the board.

```text
# tar xvf lib.tar.bz2 –C /lib

```

Copy the `ntfs-3g` executable to `/bin` on the board and grant execute permission.

```text
# chmod 777 /bin/ntfs-3g

```

Insert an NTFS USB flash drive.

Although it is mounted automatically, files cannot be written to it.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/file-system-related/okmx6ulx-linux4-1-15-exfat-ntfs-usb-support/1718864591281_8567378a_4cf8_41f9_9839_4cfcbf2a1cd6.png)

Unmount it first:

```text
umount /media/sda1
```

Then mount it with `ntfs-3g`:

```text
ntfs-3g /dev/sda1 /media/sda1
```

You can also configure automatic mounting of NTFS USB flash drives.

Modify the auto-mount script:

```text
# vi /etc/udev/scripts/mount.sh

```

The highlighted text is the modification, for reference only.

Linux3.14.38：

```text
Linux3.14.38：
MOUNT="/bin/mount"
PMOUNT="/usr/bin/pmount"
UMOUNT="/bin/umount"
NTFS="/bin/ntfs-3g"
for line in `grep -v ^# /etc/udev/mount.blacklist`
do
        if [ ` expr match "$DEVNAME" "$line" ` -gt 0 ];
        then
                logger "udev/mount.sh" "[$DEVNAME] is blacklisted, ignoring"
                exit 0
        fi
done

automount() {
        name="`basename "$DEVNAME"`"

 ! test -d "/media/$name" && mkdir -p "/media/$name"
if $NTFS $DEVNAME "/media/$name"
  then
  logger "mount.sh/ntfs-3g" "Auto-mount of [/media/$name] successful"
  touch "/tmp/.automount-$name"
elif $MOUNT -t auto $DEVNAME "/media/$name"
  then
  logger "mount.sh/automount" "Auto-mount of [/media/$name] successful"
  touch "/tmp/.automount-$name"
else
#logger "mount.sh/automount" "$MOUNT" -t auto $DEVNAME \"/media/$name\ "failed!"
  rm_dir "/media/$name"
fi
}
```

Linux4.1.15：

```text
#!/bin/sh
#
# Called from udev

#
# Attempt to mount any added block devices and umount any removed devices

MOUNT="/bin/mount"
PMOUNT="/usr/bin/pmount"
UMOUNT="/bin/umount"
NTFS="/bin/ntfs-3g"
for line in `grep -h -v ^# /etc/udev/mount.blacklist /etc/udev/mount.blacklist.d
do
        if [ ` expr match "$DEVNAME" "$line" ` -gt 0 ];
        then
                logger "udev/mount.sh" "[$DEVNAME] is blacklisted, ignoring"
                exit 0
        fi
done
automount() {
        name="`basename "$DEVNAME"`"
        ! test -d "/run/media/$name" && mkdir -p "/run/media/$name"
        # Silent util-linux's version of mounting auto
        if [ "x`readlink $MOUNT`" = "x/bin/mount.util-linux" ] ;
        then
                MOUNT="$MOUNT -o silent"
        fi
        # If filesystem type is vfat, change the ownership group to 'disk', and
        # grant it with  w/r/x permissions.
        case $ID_FS_TYPE in
        vfat|fat)
                MOUNT="$MOUNT -o umask=007,gid=`awk -F':' '/^disk/{print $3}' /e
                ;;
        # TODO
        *)
                ;;
        esac
        if $NTFS $DEVNAME "/run/media/$name"
        then
        logger "mount.sh/ntfs-3g" "Auto-mount of [/run/media/$name] successful"
        touch "/tmp/.audomount-$name"
        elif $MOUNT -t auto $DEVNAME "/run/media/$name"
        then
                logger "mount.sh/automount" "Auto-mount of [/run/media/$name] su
                touch "/tmp/.automount-$name"
        else
                #logger "mount.sh/automount" "$MOUNT -t auto $DEVNAME \"/run/med
                rm_dir "/run/media/$name"
        fi
}
```

## 3. Attachments

[exfat.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2024/zip/43558080/1723113075427-ad5af1a4-d3b3-4d93-935b-e3d421a41099.zip)
