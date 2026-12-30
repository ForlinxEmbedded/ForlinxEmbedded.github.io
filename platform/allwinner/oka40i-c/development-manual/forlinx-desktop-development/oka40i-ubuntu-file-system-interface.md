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

## 1. Extracting the File System

First locate the directory containing the file system in the `OKA40I-ubuntu16-LXDE.tar.gz` source, then extract the file system archive at the following path:

File system archive: `lichee/tools/build/rootfs_tar/OKA40I-ubuntu16-LXDE.tar.gz`

sudo tar -cvzf OKA40I-ubuntu16-LXDE.tar.gz ./* -C OKA40I-ubuntu16-LXDE/

After extraction, you will see the file system directory `OKA40I-ubuntu16-LXDE`; entering it shows the following folders:

![](https://cdn.nlark.com/yuque/0/2025/png/28753519/1749093068677-8c310b4b-55a2-4b66-b7b1-6855e9bfd787.png)

## 2. Installing QEMU

QEMU is briefly introduced here: it is a compact emulator that can emulate many hardware architectures, including ARM, x86, and AMD64/Intel64. QEMU is widely used; for example, Xen and the Android emulator are based on QEMU. In embedded development, many people use QEMU to study Linux in depth, such as exploring file systems and optimization. Now install QEMU in the virtual machine as follows: 1) Update the download sources.

```text
sudo apt-get update
```

2) Run the command to install.

```text
sudo apt-get install qemu-user-static
```

## 3. Modifying the Configuration

1) Copy QEMU's `qemu-arm-static` to the file system directory `OKA40I-ubuntu16-LXDE`, as shown below:

```text
sudo cp /usr/bin/qemu-arm-static usr/bin/
```

![](https://cdn.nlark.com/yuque/0/2025/png/28753519/1749093387654-e824cb94-e42b-4bfa-b009-56bbac464568.png)

2) Copy the PC host's DNS configuration, since the network will be needed when installing programs:

```text
sudo cp -b /etc/resolv.conf  etc/resolv.conf
```

![](https://cdn.nlark.com/yuque/0/2025/png/28753519/1749093736972-1189504d-5fb5-46ac-92f1-c00829e6c644.png)

3) Modify the download sources.

sudo vim etc/apt/sources.list

Add:

```text
deb http://ports.ubuntu.com/ubuntu-ports/ xenial main universe
deb-src http://ports.ubuntu.com/ubuntu-ports/ xenial main universe
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728722676330-f7712601-036e-43be-93ab-1caf1a99ee02.png)

## 4. Mounting the File System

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

![](https://cdn.nlark.com/yuque/0/2025/png/28753519/1749093952075-4d525fef-b53c-43e1-a3b4-3efcc76668f5.png)

## 5. Installing Software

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

![](https://cdn.nlark.com/yuque/0/2025/png/28753519/1749094177570-0ff2665b-b21c-4591-aa9e-59376d3514db.png)

3) After installation, enter `exit` to leave QEMU.

4) Run `ch-mount.sh` with the `-u` parameter to unmount the file system; a successful unmount prints the following:

![](https://cdn.nlark.com/yuque/0/2025/png/28753519/1749094277671-9815806e-6707-4f38-a4fd-647031447e71.png)

**Note: Exiting with `exit` only leaves the QEMU emulator; it does not unmount the file system. Be sure to run the script to unmount it.**

## **6. Packaging the File System**

1) After completing the steps above, compress all files in the current folder with `tar` and name the archive `OKA40I-ubuntu16-LXDE.tar.gz`, as shown below:

```text
sudo tar -cvpzf OKA401-ubuntu16-LXDE.tar.gz ./*
```

![](https://cdn.nlark.com/yuque/0/2025/png/28753519/1749094494270-076d03ce-5b13-4d57-b8ad-bb53b7fb6db6.png)

2) After compression, grant appropriate permissions to the file system archive `OKA40I-ubuntu16-LXDE.gz`, as shown below:

```text
sudo chmod a+w OKA40I-ubuntu16-LXDE.tar.gz
```

![](https://cdn.nlark.com/yuque/0/2025/png/28753519/1749094508064-96bb1151-3fec-4552-88fd-6b254c50ed7a.png)

3) Replace the old file system archive in the parent directory with the newly created archive.

4) Rebuild and package to generate a new image and flash it to the development board.

![](https://cdn.nlark.com/yuque/0/2025/png/28753519/1749094649861-2cf70b2b-aa11-4b82-84a6-31183be66c31.png)

## 7. Test Method

After flashing to the board, start `minicom` in the terminal to verify that it was installed, as shown below:

![](https://cdn.nlark.com/yuque/0/2025/png/28753519/1749094710099-22b1cffa-3d20-4c6a-b565-c9c04f34e91a.png)

As shown in the red box above, `minicom` was launched from the terminal, confirming that it was installed successfully in QEMU. This completes Ubuntu file system customization. With this method you can customize a file system to your needs, install required software, or uninstall factory software you do not need in the same way, reducing workload and facilitating mass production.

## II. Trimming the File System

Trimming the file system means uninstalling pre-installed software to free up storage space. Because the preparatory steps for trimming are the same as for adding software to the file system, refer to Sections 1–4 above if anything is unclear before trimming.

## 1. Uninstalling Software

1.1 Enter `dpkg --list` and press Enter; the terminal lists all software installed on your system.

![](https://cdn.nlark.com/yuque/0/2025/png/28753519/1749095732187-ead92b88-55fa-40d1-bb92-8fc29042b14a.png)

1.2 Find the name of the software to uninstall in the terminal; the list is sorted alphabetically.

1.3 Use `apt-get remove` to uninstall unneeded software as required. Firefox, Git, and QtCreate are used as examples below: ![](https://cdn.nlark.com/yuque/0/2025/png/28753519/1749095845203-def080c4-498d-4011-ade4-707fc687f0c4.png)

1.3 Use `apt-get remove` to uninstall unneeded software as required. Firefox, Git, and QtCreate are used as examples below:

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728722679792-07bd375b-cb5e-4511-a458-e7296da4e681.png)

Users may uninstall software according to their needs; the example only demonstrates removing unneeded software and tools. The test audio files and test programs included in the file system can also be deleted to free up storage space.

1.4 After uninstalling unneeded software and tools, exit QEMU and unmount the file system, then repackage and rebuild the system; the steps are the same as in Sections 5–6 above.

## 2. Test Method

After flashing the compiled image to the development board, run `df -h` to check file system disk usage; you will see that the trimmed file system has freed up storage space, as shown below:

![](https://cdn.nlark.com/yuque/0/2025/png/28753519/1749101837039-f9fedd9e-e87a-45b7-83b2-2dbf31768479.png)
