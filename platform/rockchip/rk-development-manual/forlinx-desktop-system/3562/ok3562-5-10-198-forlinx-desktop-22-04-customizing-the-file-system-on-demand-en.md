# OK3562 5.10.198 Forlinx Desktop 22.04 Customizing the File System on Demand

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/12/2026 | V1.0 | Initial release |


## Overview

This manual describes file system customization on the OK3562-C development board. Users can follow the steps below.

## Scope

This manual applies primarily to the Forlinx OK3562-C platform running Forlinx Desktop 22.04. Other platforms may use it as a reference, but details differ between platforms and customers should adapt the steps accordingly.

## 1. Customizing Software into the File System

Forlinx Desktop (Ubuntu) runs Lubuntu, Ubuntu's official operating system for embedded devices. It includes common commands such as `apt-get` and `ldd`, so software can be installed online directly with `apt-get` without cross-compilation or porting. However, after every image reflash, previously installed software is lost and must be installed again. With many boards, installing on each board individually increases workload and is inconvenient for mass production. Packaging the software directly into the image avoids online installation after each flash; this is file system customization.

### 1.1 Extract the File System

Locate the 3562 Ubuntu file system folder. In `OK3562-linux-source/ubuntu`, mount the file system image to another folder, so first create a mount folder:

```text
mkdir 1
```text
If you mount the image directly without expanding it, adding files will fail due to insufficient space. Expand the image file before mounting:

```text
# Install the expansion tool
sudo apt-get update
sudo apt-get install qemu-utils -y
# Expand the image file to 6.2G (adjust as needed)
sudo qemu-img resize jammy-rootfs.img 6.2G
# Sync the added size into the file system
losetup -a | grep jammy
sudo e2fsck -f /dev/loopX   # X is the number shown by the previous command
sudo resize2fs /dev/loopX
sudo losetup -d /dev/loopX
# Mount the image to the folder
sudo mount jammy-rootfs.img ./1
# Verify that the expansion took effect
df -h ./1
```text
### 1.2 Install QEMU

QEMU is a compact emulator that can emulate many hardware architectures (ARM, x86, AMD64/Intel64, etc.) and is widely used, for example in Xen and the Android emulator. Install it in the virtual machine:

```text
sudo apt-get update
sudo apt-get install qemu-user-static
```text
### 1.3 Modify the Configuration

1. Copy QEMU's `qemu-arm-static` into the file system directory:

```text
sudo cp /usr/bin/qemu-arm-static usr/bin/
```text
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3562/ok3562-5-10-198-forlinx-desktop-22-04-customizing-the-file-system-on-demand-en/1755485843394_1ddee727_65b2_48ee_a54f_11315c728041.png)

2. Copy the host DNS configuration because installing programs requires network access:

```text
sudo cp -b /etc/resolv.conf  etc/resolv.conf
```text
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3562/ok3562-5-10-198-forlinx-desktop-22-04-customizing-the-file-system-on-demand-en/1755485872426_062083d2_7564_4268_b283_ee3232d14bfd.png)

3. Modify the package sources:

```text
sudo vim etc/apt/sources.list
```text
Add:

```text
deb-src http://ports.ubuntu.com/ubuntu-ports/ jammy main restricted universe multiverse
deb-src http://ports.ubuntu.com/ubuntu-ports/ jammy-updates main restricted universe multiverse
deb-src http://ports.ubuntu.com/ubuntu-ports/ jammy-security main restricted universe multiverse
deb-src http://ports.ubuntu.com/ubuntu-ports/ jammy-backports main restricted universe multiverse
```text
### 1.4 Mount the File System

A script is used to mount and unmount the file system.

1. Use the provided `ch-mount.sh` script: [ch-mount.sh](https://forlinx-book.yuque.com/attachments/yuque/0/2026/sh/47472596/1773363090831-3984b708-eb1f-42c8-ae8b-90dfd19a4dae.sh)
2. Grant executable permission:

```text
sudo chmod 777 ch-mount.sh
```text
3. Mount the file system by running the script with `-m`:

```text
sudo ./ch-mount.sh -m ./
```text
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3562/ok3562-5-10-198-forlinx-desktop-22-04-customizing-the-file-system-on-demand-en/1761900497294_407e2736_069c_4b88_a0ff_cc742b2d082d.png)

### 1.5 Install Software

With the file system mounted under QEMU, you can install the software you need.

1. Update the package index:

```text
apt update
```text
**Note:** Updating may fail due to insufficient permissions on `/tmp`; grant permissions with `chmod`. It is best to disable the firewall as well.

```text
chmod 777 /tmp
```text
2. Install the required software with `apt-get`. Here `minicom` is installed as an example:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3562/ok3562-5-10-198-forlinx-desktop-22-04-customizing-the-file-system-on-demand-en/1761900548090_34312fa5_4950_48a2_945f_27526ec241be.webp)

3. After installation, exit QEMU with `exit`.
4. Unmount the file system by running `ch-mount.sh -u`:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3562/ok3562-5-10-198-forlinx-desktop-22-04-customizing-the-file-system-on-demand-en/1761900583467_61cdd830_7a8b_422e_a1f8_a452dadde57d.png)

**Note:** Running `exit` only leaves the QEMU emulator; it does not unmount the file system. You must run the script to unmount it.

To modify scripts or configuration files in the file system, edit the corresponding files in the mounted state shown below, then unmount in the same way.

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3562/ok3562-5-10-198-forlinx-desktop-22-04-customizing-the-file-system-on-demand-en/1761900497294_407e2736_069c_4b88_a0ff_cc742b2d082d.webp)

**Note:** If `apt` installation fails with the error shown below, fix it with the following commands and retry:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3562/ok3562-5-10-198-forlinx-desktop-22-04-customizing-the-file-system-on-demand-en/1761901015301_855e965b_0595_419e_b7bc_cfc7e897f663.png)

```text
mkdir -p /var/cache/apt/archives/partial
chmod -R 755 /var/cache/apt/archives
```text
### 1.6 Unmount the File System

```text
sudo umount ./1
```text
Then repackage the image and flash it for testing.
