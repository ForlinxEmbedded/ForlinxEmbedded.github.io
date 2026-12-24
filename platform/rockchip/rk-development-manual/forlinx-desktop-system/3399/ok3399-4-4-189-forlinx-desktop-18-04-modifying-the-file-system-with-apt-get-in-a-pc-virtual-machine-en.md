# OK3399 4.4.189 Forlinx Desktop 18.04 Modifying the File System with apt-get in a PC Virtual Machine

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/06/2025 | V1.0 | Initial release |


## Overview

This manual describes how to modify the file system with `apt-get` in a PC virtual machine.

First, install the QEMU environment in the VM:

```text
forlinx@ubuntu:$ sudo apt-get install qemu-user-static
```text
Expand and mount `OK3399-desktop-release/rootfs/ubuntu.img` from the Forlinx Desktop source directory:

```text
forlinx@ubuntu:~/OK3399-desktop-release/rootfs$ sudo fsck.ext3 -f IMAGE
forlinx@ubuntu:~/OK3399-desktop-release/rootfs$ sudo resize2fs IMAGE SIZE
```text
`IMAGE` is the name of the image to modify; `SIZE` is the number of blocks, where each block is 4 KB (for example, `SIZE=783770` gives about 3.2 GB and `SIZE=1250000` gives about 5 GB). Expand to the capacity required. The size of `ubuntu.img` is related to the development board's `rootfs` partition: expanding to 5 GB is safe; for larger sizes, check the board's `rootfs` partition size first — `ubuntu.img` must be no larger than the `rootfs` partition. For how to modify the `rootfs` partition, see the Forlinx forum knowledge base: [http://bbs.witech.com.cn/portal.php?mod=view&aid=410](http://bbs.witech.com.cn/portal.php?mod=view&aid=410)

After expanding, mount `ubuntu.img` to the `target` directory:

```text
forlinx@ubuntu:~/OK3399-desktop-release/rootfs$ sudo mount ubuntu.img target/
forlinx@ubuntu:~/OK3399-desktop-release/rootfs$ cd target
```text
Modify the configuration:

```text
forlinx@ubuntu:~/OK3399-desktop-release/rootfs/target$ sudo cp /usr/bin/qemu-arm-static usr/bin/
```text
Copy the host DNS configuration because installing packages requires network access:

```text
forlinx@ubuntu:~/OK3399-desktop-release/rootfs/target$ sudo cp -b /etc/resolv.conf etc/resolv.conf
forlinx@ubuntu:~/OK3399-desktop-release/rootfs/target$ sudo vim etc/apt/source.list
```text
Add:

```text
deb http://ports.ubuntu.com/ubuntu-ports/ xenial main universe
deb-src http://ports.ubuntu.com/ubuntu-ports/ xenial main universe
```text
Create a QEMU mount script:

```text
forlinx@ubuntu:~/OK3399-desktop-release/rootfs/target$ cd ..
forlinx@ubuntu:~/OK3399-desktop-release/rootfs$ touch mount.sh
forlinx@ubuntu:~/OK3399-desktop-release/rootfs$ vi mount.sh
```text
Add the following content:

```text
#!/bin/bash

function mnt() {
echo "MOUNTING"
sudo mount -t proc /proc ${2}proc
sudo mount -t sysfs /sys ${2}sys
sudo mount -o bind /dev ${2}dev

sudo chroot ${2}
}

function umnt() {
echo "UNMOUNTING"
sudo umount ${2}proc
sudo umount ${2}sys
sudo umount ${2}dev

}


if [ "$1" == "-m" ] && [ -n "$2" ] ;
then
mnt $1 $2
elif [ "$1" == "-u" ] && [ -n "$2" ];
then
umnt $1 $2
else
echo ""
echo "Either 1'st, 2'nd or both parameters were missing"
echo ""
echo "1'st parameter can be one of these: -m(mount) OR -u(umount)"
echo "2'nd parameter is the full path of rootfs directory(with trailing '/')"
echo ""
echo "For example: ch-mount -m /media/sdcard/"
echo ""
echo 1st parameter : ${1}
echo 2nd parameter : ${2}
fi
```text
Save and exit:

```text
forlinx@ubuntu:~/OK3399-desktop-release/rootfs$ chmod +x mount.sh
forlinx@ubuntu:~/OK3399-desktop-release/rootfs$ sudo ./mount.sh -m target/
```text
`ubuntu.img` is now mounted through QEMU and the prompt changes to `root@ubuntu:/#`. Any `apt` operations performed here are saved in `ubuntu.img`. Make the required changes, exit with `exit`, and unmount:

```text
forlinx@ubuntu:~/OK3399-desktop-release/rootfs$ sudo ./mount.sh -u target/
forlinx@ubuntu:~/OK3399-desktop-release/rootfs$ sudo umount target/
```text
Finally, run the build script to generate `update.img`.
