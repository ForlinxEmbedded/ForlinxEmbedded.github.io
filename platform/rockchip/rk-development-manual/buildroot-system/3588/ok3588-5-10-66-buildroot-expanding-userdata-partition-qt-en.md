# OK3588 5.10.66 Buildroot Expanding the userdata Partition for Qt

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 27/04/2025 | V1.0 | Initial release |

## Overview

In the OK3588 Linux 5.10.66 + Qt system, the `userdata` partition is not expanded by default, so it must be expanded manually each time.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 27/04/2025 | V1.0 | Initial release |

## Requirements

In the OK3588 Linux 5.10.66 + Qt system, the `userdata` partition is not expanded by default, so it must be expanded manually each time. The following describes how to automatically expand the `userdata` partition by modifying the source code.

## Modification Method

### Mounting the Filesystem Image in the Source Code

Source path: `OK3588_Linux_fs`

```text
$ cd linuxfs/
$ mkdir fs
$ sudo mount prebuild_rootfs.img fs/
```

### Adding the File S99Init.sh

Add the `S99Init.sh` file under `/etc/init.d`.

```shell
#!/bin/sh

start() {
/sbin/resize2fs /dev/mmcblk0p6
/sbin/resize2fs /dev/mmcblk0p8

/bin/umount /dev/mmcblk0p8 
sleep 0.1
/sbin/e2fsck  -f /dev/mmcblk0p8
sleep 0.1
tune2fs -m 1 /dev/mmcblk0p8    # reduce the reserved partition
/bin/mount /dev/mmcblk0p8 /userdata/

sync
}

case "$1" in
        start)
                "$1";;
        *)
                echo "Usage: $0 {start}"
                exit 1
esac
```

Add executable permission:

```text
$ sudo chmod +x S99Init.sh
```

### Configuration File rcS

Add the following command to the `/etc/init.d/rcS` file.

```text
#!/bin/sh


# Start all init scripts in /etc/init.d
# executing them in numerical order.
#
for i in /etc/init.d/S??* ;do

     # Ignore dangling symlinks (if any).
     [ ! -f "$i" ] && continue

     case "$i" in
        *.sh)
            # Source shell script for speed.
            (
                trap - INT QUIT TSTP
                set start
                . $i
            )
            ;;
        *)
            # No sh extension, so fork subprocess.
            $i start
            ;;
    esac
done

rm /etc/init.d/S99Init.sh && sed -i "\|/etc/init.d/rcS|d" "$0"

```

### Mounting the Filesystem Image in the Source Code

Source path: `OK3588_Linux_fs/linuxfs`

```text
$ sudo umount fs
```

Finally, refer to the compilation manual to compile the source code and verify.

## Adding the Method in the Buildroot Source

Add `OK3588-linux-fs/buildroot/board/forlinx/ok3588/fs-overlay` in the source code.

Perform the file-adding steps from the previous section in this path. Buildroot must then be recompiled.
