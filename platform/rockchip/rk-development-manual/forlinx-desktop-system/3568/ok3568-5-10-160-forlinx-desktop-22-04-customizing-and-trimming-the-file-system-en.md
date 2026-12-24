# OK3568 5.10.160 Forlinx Desktop 22.04 Customizing and Trimming the File System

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

This manual describes the file system interface on the OK3568-C development board. Users can follow the steps below.

## Scope

This manual applies primarily to the Forlinx OK3568-C platform running Forlinx Desktop 22.04. Other platforms may use it as a reference, but details differ between platforms and customers should adapt the steps accordingly.

## 1. Customizing Software into the File System

Forlinx Desktop (Ubuntu) runs Lubuntu, Ubuntu's official operating system for embedded devices. It includes common commands such as `apt-get` and `ldd`, so software can be installed online directly with `apt-get` without cross-compilation or porting. However, after every image reflash, previously installed software is lost and must be installed again. With many boards, installing on each board individually increases workload and is inconvenient for mass production. Packaging the software directly into the image avoids online installation after each flash; this is file system customization.

### 1.1 Extract the File System

First, locate the file system directory of the `OK3568-desktop-release` source and mount the image at `OK3568_Linux_fs/ubuntu/2`. Entering this directory shows the folders below:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-customizing-and-trimming-the-file-system-en/1755485610744_b879d96e_bc9a_4fc6_93cb_bf867f5a4d6e.png)

### 1.2 Install QEMU

QEMU is a compact emulator that can emulate many hardware architectures: ARM, x86, AMD64/Intel64, and others. It is widely used (for example, Xen and the Android emulator are based on QEMU). In embedded development, QEMU is commonly used to study Linux file systems and optimizations. Install QEMU in the virtual machine as follows:

1. Update the package index:

```text
sudo apt-get update
```text
2. Install QEMU:

```text
sudo apt-get install qemu-user-static
```text
### 1.3 Modify the Configuration

1. Copy QEMU's `qemu-arm-static` into the file system directory `OK3568-linux-ubuntu`:

```text
sudo cp /usr/bin/qemu-arm-static usr/bin/
```text
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-customizing-and-trimming-the-file-system-en/1755485843394_1ddee727_65b2_48ee_a54f_11315c728041.png)

2. Copy the host DNS configuration because installing programs requires network access:

```text
sudo cp -b /etc/resolv.conf  etc/resolv.conf
```text
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-customizing-and-trimming-the-file-system-en/1755485872426_062083d2_7564_4268_b283_ee3232d14bfd.png)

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
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-customizing-and-trimming-the-file-system-en/1755486065035_fff21336_3102_4210_b190_1d82f37b632b.png)

### 1.4 Mount the File System

A script is used to mount and unmount the file system.

1. You can directly use the provided `ch-mount.sh` script.
2. Grant executable permission:

```text
sudo chmod 777 ch-mount.sh
```text
3. Mount the file system by running the script with `-m`:

```text
sudo ./ch-mount.sh -m ./
```text
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-customizing-and-trimming-the-file-system-en/1755486379356_04ee2aeb_366a_4f30_ab72_36e870afe6b2.png)

### 1.5 Install Software

With the file system mounted under QEMU, you can now install the software you need.

1. Update the package index:

```text
apt update
```text
**Note:** Updating the package index may fail due to insufficient permissions on `/tmp`; grant permissions with `chmod`. It is also best to disable the firewall.

```text
chmod 777 /tmp
```text
2. Install the required software with `apt-get`. Here `minicom`, a serial testing tool, is installed as an example:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-customizing-and-trimming-the-file-system-en/1755486447355_1fcfe9fe_f9a0_44b0_bf0d_61fcc0a9b6cb.png)

3. After installation, exit QEMU with `exit`.
4. Unmount the file system by running `ch-mount.sh -u`:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-customizing-and-trimming-the-file-system-en/1755486482379_a7a3a068_392b_4045_89e8_007693119539.png)

**Note:** Running `exit` only leaves the QEMU emulator; it does not unmount the file system. You must run the script to unmount it.

### 1.6 Repackage the File System

1. Compress all files in the current folder with `tar`, naming the archive `OK3568-linux-ubuntu.tar.gz`:

```text
sudo tar -cvzf OK3568-linux-ubuntu.tar.gz ./*
```text
2. Grant write permission to the archive:

```text
sudo chmod a+w OK3568-linux-ubuntu.tar.gz
```text
![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-customizing-and-trimming-the-file-system-en/1755486546565_2f9f5cba_9489_4a12_9b25_83f96486233a.png)

3. Replace the old file system archive in the parent directory with the newly created one:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-customizing-and-trimming-the-file-system-en/1755486620995_a76034f7_2efa_4f58_b488_41b1c9f2aee2.png)

4. Rebuild and package the image, then flash it to the development board.

### 1.7 Verification

After flashing, start `minicom` in a terminal to verify that it was installed:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-customizing-and-trimming-the-file-system-en/1755486663423_376464c9_b151_4ade_850b_5fe8c2f582f0.png)

`minicom` starts from the terminal, confirming that the QEMU installation succeeded. In this way, you can customize the Ubuntu file system to install the software you need and remove factory software you do not need, reducing workload and supporting mass production.

## 2. Trimming the File System

Trimming the file system removes preinstalled software to free storage space. The preparation steps are the same as for adding software; see sections 1.1–1.4 above.

### 2.1 Removing Software

1. Run `dpkg --list` and press Enter; the terminal lists all installed packages:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-customizing-and-trimming-the-file-system-en/1755486689291_622a49d5_c222_4aa6_aa5e_13473c22b31c.png)

2. Find the names of the packages you want to remove (the list is sorted alphabetically):

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-customizing-and-trimming-the-file-system-en/1755486728744_0e6695fc_f6ed_4fbe_9fa3_10fb92ef90d1.png)

3. Use `apt-get remove` to uninstall unneeded packages. The example removes `firefox`, `git`, and `QtCreator`:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-customizing-and-trimming-the-file-system-en/1728722679792_07bd375b_cb5e_4511_a458_e7296da4e681.webp)

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-customizing-and-trimming-the-file-system-en/1728722680045_6b67f3bc_15a1_41c2_91e7_3065b8689922.webp)

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-customizing-and-trimming-the-file-system-en/1728722680265_ca850da5_77fc_4ede_b44b_c90a57b3a1dd.webp)

Remove software according to your needs. The test audio files and test programs included in the file system can also be deleted to free space.

4. After removing unneeded software and tools, exit QEMU and unmount the file system, then repackage and rebuild as described in sections 1.5–1.6.

### 2.2 Verification

After flashing the built image to the board, run `df -h` to check disk usage; the trimmed file system shows more free space:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-160-forlinx-desktop-22-04-customizing-and-trimming-the-file-system-en/1755486821013_eba10752_a3be_4195_9c7e_6ff177e6aadb.png)

## Attachment

[ch-mount.sh](https://forlinx-book.yuque.com/attachments/yuque/0/2025/sh/58711201/1755497869890-f2b83273-d574-40c3-bd7b-1cc53f550b4b.sh)
