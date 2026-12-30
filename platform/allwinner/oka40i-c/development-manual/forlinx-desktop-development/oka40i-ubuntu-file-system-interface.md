# OKA40i Ubuntu File System Interface Application Note

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKA40i-C platforms running Forlinx Desktop 16.04. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 05/06/2025 | V1.0 | Initial Version |

## Overview

This document introduces the file system interface on the OKA40I-C development board; users can refer to it for operation.

## I. Customizing Software into the File System

### 1. Extracting the File System

First locate the directory containing the file system in the `OKA40I-ubuntu16-LXDE.tar.gz` source, then extract the file system archive at the following path:

File system archive: `lichee/tools/build/rootfs_tar/OKA40I-ubuntu16-LXDE.tar.gz`

sudo tar -cvzf OKA40I-ubuntu16-LXDE.tar.gz ./* -C OKA40I-ubuntu16-LXDE/

After extraction, you will see the file system directory `OKA40I-ubuntu16-LXDE`; entering it shows the following folders:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/forlinx-desktop-development/oka40i-ubuntu-file-system-interface/1749093068677_8c310b4b_55a2_4b66_b7b1_6855e9bfd787.png)

### 2. Installing QEMU

QEMU is briefly introduced here: it is a compact emulator that can emulate many hardware architectures, including ARM, x86, and AMD64/Intel64. QEMU is widely used; for example, Xen and the Android emulator are based on QEMU. In embedded development, many people use QEMU to study Linux in depth, such as exploring file systems and optimization. Now install QEMU in the virtual machine as follows: 1) Update the download sources.

```text
sudo apt-get update
```

2) Run the command to install.

```text
sudo apt-get install qemu-user-static
```

### 3. Modifying the Configuration

1) Copy QEMU's `qemu-arm-static` to the file system directory `OKA40I-ubuntu16-LXDE`, as shown below:

```text
sudo cp /usr/bin/qemu-arm-static usr/bin/
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/forlinx-desktop-development/oka40i-ubuntu-file-system-interface/1749093387654_e824cb94_e42b_4bfa_b009_56bbac464568.png)

2) Copy the PC host's DNS configuration, since the network will be needed when installing programs:

```text
sudo cp -b /etc/resolv.conf  etc/resolv.conf
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/forlinx-desktop-development/oka40i-ubuntu-file-system-interface/1749093736972_1189504d_5fb5_46ac_92f1_c00829e6c644.png)

3) Modify the download sources.

sudo vim etc/apt/sources.list

Add:

```text
deb http://ports.ubuntu.com/ubuntu-ports/ xenial main universe
deb-src http://ports.ubuntu.com/ubuntu-ports/ xenial main universe
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/forlinx-desktop-development/oka40i-ubuntu-file-system-interface/1728722676330_f7712601_036e_43be_93ab_1caf1a99ee02.png)

### 4. Mounting the File System

Here the file system is mounted and unmounted through a script, so you need to write a script to mount and unmount it.

1) You can directly use the provided `ch-mount.sh` script.

2) Set execute permission on this shell script, as shown below:

```text
sudo chmod 777 ch-mount.sh
```

3) Mount the file system.

Run the `ch-mount.sh` script with the `-m` parameter; a successful mount is shown below:

```text
sudo ./ch-mount.sh -m ./
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/forlinx-desktop-development/oka40i-ubuntu-file-system-interface/1749093952075_4d525fef_b53c_43e1_a3b4_3efcc76668f5.png)

### 5. Installing Software

The file system was mounted under the QEMU emulator above, so you can now install the software you need.

1) Update the download sources.

```text
apt update
```

**Note: Updating the download sources may report an error because the `tmp` folder does not have sufficient permissions; use `chmod` to grant permissions.**

**As follows:**

```text
chmod 777 /tmp
```

2) Install software.

At this point you can install the required software with `apt-get` as needed. Here we install the `minicom` serial test tool, as shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/forlinx-desktop-development/oka40i-ubuntu-file-system-interface/1749094177570_0ff2665b_b21c_4591_aa9e_59376d3514db.png)

3) After installation, enter `exit` to leave QEMU.

4) Run `ch-mount.sh` with the `-u` parameter to unmount the file system; a successful unmount prints the following:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/forlinx-desktop-development/oka40i-ubuntu-file-system-interface/1749094277671_9815806e_6707_4f38_a4fd_647031447e71.png)

**Note: Exiting with `exit` only leaves the QEMU emulator; it does not unmount the file system. Be sure to run the script to unmount it.**

### 6. Packaging the File System

1) After completing the steps above, compress all files in the current folder with `tar` and name the archive `OKA40I-ubuntu16-LXDE.tar.gz`, as shown below:

```text
sudo tar -cvpzf OKA401-ubuntu16-LXDE.tar.gz ./*
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/forlinx-desktop-development/oka40i-ubuntu-file-system-interface/1749094494270_076d03ce_5b13_4d57_b8ad_bb53b7fb6db6.png)

2) After compression, grant appropriate permissions to the file system archive `OKA40I-ubuntu16-LXDE.gz`, as shown below:

```text
sudo chmod a+w OKA40I-ubuntu16-LXDE.tar.gz
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/forlinx-desktop-development/oka40i-ubuntu-file-system-interface/1749094508064_96bb1151_3fec_4552_88fd_6b254c50ed7a.png)

3) Replace the old file system archive in the parent directory with the newly created archive.

4) Rebuild and package to generate a new image and flash it to the development board.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/forlinx-desktop-development/oka40i-ubuntu-file-system-interface/1749094649861_2cf70b2b_aa11_4b82_84a6_31183be66c31.png)

### 7. Test Method

After flashing to the board, start `minicom` in the terminal to verify that it was installed, as shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/forlinx-desktop-development/oka40i-ubuntu-file-system-interface/1749094710099_22b1cffa_3d20_4c6a_b565_c9c04f34e91a.png)

As shown in the red box above, `minicom` was launched from the terminal, confirming that it was installed successfully in QEMU. This completes Ubuntu file system customization. With this method you can customize a file system to your needs, install required software, or uninstall factory software you do not need in the same way, reducing workload and facilitating mass production.

## II. Trimming the File System

Trimming the file system means uninstalling pre-installed software to free up storage space. Because the preparatory steps for trimming are the same as for adding software to the file system, refer to Sections 1–4 above if anything is unclear before trimming.

### 1. Uninstalling Software

1.1 Enter `dpkg --list` and press Enter; the terminal lists all software installed on your system.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/forlinx-desktop-development/oka40i-ubuntu-file-system-interface/1749095732187_ead92b88_55fa_40d1_bb92_8fc29042b14a.png)

1.2 Find the name of the software to uninstall in the terminal; the list is sorted alphabetically.

1.3 Use `apt-get remove` to uninstall unneeded software as required. Firefox, Git, and QtCreate are used as examples below: ![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/forlinx-desktop-development/oka40i-ubuntu-file-system-interface/1749095845203_def080c4_498d_4011_ade4_707fc687f0c4.png)

1.3 Use `apt-get remove` to uninstall unneeded software as required. Firefox, Git, and QtCreate are used as examples below:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/forlinx-desktop-development/oka40i-ubuntu-file-system-interface/1728722679792_07bd375b_cb5e_4511_a458_e7296da4e681.png)

Users may uninstall software according to their needs; the example only demonstrates removing unneeded software and tools. The test audio files and test programs included in the file system can also be deleted to free up storage space.

1.4 After uninstalling unneeded software and tools, exit QEMU and unmount the file system, then repackage and rebuild the system; the steps are the same as in Sections 5–6 above.

### 2. Test Method

After flashing the compiled image to the development board, run `df -h` to check file system disk usage; you will see that the trimmed file system has freed up storage space, as shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/oka40i-c/development-manual/forlinx-desktop-development/oka40i-ubuntu-file-system-interface/1749101837039_f9fedd9e_e87a_45b7_83b2_2dbf31768479.png)
