# OK3588 5.10.66 Forlinx Desktop 20.04 Expanding the Ubuntu Image

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 31/12/2025 | V1.0 | Initial release |


## Overview

Expand the Ubuntu file system image before mounting it.

## 1. Background

After mounting Ubuntu according to the compilation manual, the chroot root file system partition is nearly full (usage around 100%), so copying large files fails with an out-of-space error. Expanding the image allows files to be installed.

## 2. Procedure

First back up the file system image:

```text
cp focal-rootfs.img focal-rootfs.img.bak
```text
The default image is about 3.2 GB with 99% usage. Add 10 GB of space:

```text
sudo dd if=/dev/zero bs=1M count=10240 >> focal-rootfs.img conv=notrunc
```text
Re-associate the loop device:

```text
sudo losetup -fP focal-rootfs.img
```text
Check which loop device was assigned:

```text
losetup -l
```text
Assuming the output is `/dev/loop0`, run a file system check:

```text
sudo e2fsck -f /dev/loop0
```text
Expand the file system:

```text
sudo resize2fs /dev/loop0
```text
Detach the loop device:

```text
sudo losetup -d /dev/loop0
```text
Remount to verify:

```text
sudo mount -o loop focal-rootfs.img rootfs
df -h rootfs
```text
Bind the required virtual file systems:

```text
sudo mount -t proc proc ./rootfs/proc
sudo mount -t sysfs sys ./rootfs/sys
sudo mount -o bind /dev ./rootfs/dev
```text
Set the mounted Ubuntu root file system as the root directory:

```text
cd rootfs/
sudo chroot ./
```text
Test:

```text
chmod 1777 /tmp
apt update
```text
Press **Ctrl+D** to exit `chroot`, then unmount:

```text
cd ..
sudo umount ./rootfs/dev
sudo umount ./rootfs/sys
sudo umount ./rootfs/proc
sudo umount rootfs
```text
