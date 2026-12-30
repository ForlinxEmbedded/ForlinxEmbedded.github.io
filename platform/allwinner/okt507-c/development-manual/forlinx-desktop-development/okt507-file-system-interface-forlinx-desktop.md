# OKT507 File System Interface (Forlinx Desktop Application Note)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKT507-C platforms running Forlinx Desktop 18.04. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 26/12/2022 | V1.0 | Initial Version |
| 08/10/2023 | V1.1 | Added a chapter on trimming the file system. |

## Overview

This document introduces the file system interface on the OKT507-C development board; users can refer to it for operation.

## I. Customizing Software into the File System

The Forlinx Desktop (Ubuntu) system runs Lubuntu, the official Ubuntu operating system built for embedded devices. It includes common commands such as `apt-get` and `ldd`, so software can be installed online directly with `apt-get` without tedious cross-compilation and porting. However, every time the image is reflashed, previously installed software is lost and must be reinstalled. Furthermore, with many boards, each board needs `apt-get` installation individually, increasing workload and hindering mass production. Therefore, it is desirable to package the software into the image so no online `apt-get` installation is needed after flashing; this involves customizing the file system.

## 1. Extracting the File System

First locate the directory containing the file system in the `OKT507-desktop-release` source code, then extract the file system archive at the following path:

OKT507-desktop-release/ubuntu

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728722675391-02b57c36-33c8-46fe-b829-29ff4ec02e82.png)

After extraction, you can see the file system directory `OKT507-linux-ubuntu`; entering it shows the following folders:

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728722675642-5b213b94-fc42-41d9-bd2a-8f46d4e64d9f.png)

## 2. Installing QEMU

QEMU is briefly introduced here: it is a compact emulator that can emulate many hardware architectures, including ARM, x86, and AMD64/Intel64. QEMU is widely used; for example, Xen and the Android emulator are based on QEMU. In embedded development, many people use QEMU to study Linux in depth, such as exploring file systems and optimization.

Now install QEMU in the virtual machine as follows:

1) Update the download sources.

```text
sudo apt-get update
```

2) Run the command to install.

```text
sudo apt-get install qemu-user-static
```

## 3. Modifying the Configuration

1) Copy QEMU's `qemu-arm-static` to the file system directory `OKT507-linux-ubuntu`, as shown below:

```text
sudo cp /usr/bin/qemu-arm-static usr/bin/
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728722675844-df03eeed-52ea-4622-a7d5-c02b117af380.png)

2) Copy the PC host's DNS configuration, since the network will be needed when installing programs:

```text
sudo cp -b /etc/resolv.conf  etc/resolv.conf
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728722676065-1bf9c6d1-4a15-44a8-9d17-b2261724a729.png)

3) Modify the download sources.

```text
sudo vim etc/apt/sources.list
```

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

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728722676614-8c449f8a-75a2-4546-a6d0-97db572936f9.png)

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

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728722676859-67e3c800-7095-40a8-9964-d7ce1d4f85a0.png)

3) After installation, enter `exit` to leave QEMU.

4) Run `ch-mount.sh` with the `-u` parameter to unmount the file system; a successful unmount prints the following:

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728722677088-28083c99-e238-4fd5-9202-106f5748898b.png)

**Note: Exiting with `exit` only leaves the QEMU emulator; it does not unmount the file system. Be sure to run the script to unmount it.**

## 6. Packaging the File System

1) After completing the steps above, compress all files in the current folder with `tar` and name the archive `OKT507-linux-ubuntu.tar.gz`, as shown below:

```text
sudo tar -cvzf OKT507-linux-ubuntu.tar.gz ./*
```

2) After compression, grant appropriate permissions to the file system archive `OKT507-linux-ubuntu.tar.gz`, as shown below:

```text
sudo chmod a+w OKT507-linux-ubuntu.tar.gz
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728722677325-48868a31-e627-4263-8e76-862537675162.png)

3) Replace the old file system archive in the parent directory with the newly created archive.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728722677531-72960903-7cbd-4b16-9866-7c886c98e2aa.png)

4) Rebuild and package to generate a new image and flash it to the development board.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728722677853-68b39b43-366e-43fc-8f3d-373b5b7ca33d.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728722678205-6aa28c8e-ff38-434f-8a67-6968d492e9b4.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728722678574-030b15d6-41c1-4473-9592-1a3e2d7cc5bf.png)

## 7. Test Method

After flashing to the board, start `minicom` in the terminal to verify that it was installed, as shown below:

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728722678845-8e0c25dd-4c02-4594-bad2-91df717542f4.png)

As shown in the red box above, `minicom` was launched from the terminal, confirming that it was installed successfully in QEMU. This completes Ubuntu file system customization. With this method you can customize a file system to your needs, install required software, or uninstall factory software you do not need in the same way, reducing workload and facilitating mass production.

## II. Trimming the File System

Trimming the file system means uninstalling pre-installed software to free up storage space. Because the preparatory steps for trimming are the same as for adding software to the file system, refer to Sections 1–4 above if anything is unclear before trimming.

## 1. Uninstalling Software

1.1 Enter `dpkg --list` and press Enter; the terminal outputs the list of all software installed on your system.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728722679145-dd38a7fc-e968-4cf5-8253-619626293e4d.png)

1.2 Find the name of the software to uninstall in the terminal; the list is sorted alphabetically.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728722679462-6d345d1d-0da1-40dd-95a2-1ad2b2c8fb24.png)

1.3 Use `apt-get remove` to uninstall unneeded software as required. Firefox, Git, and QtCreate are used as examples below:

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728722679792-07bd375b-cb5e-4511-a458-e7296da4e681.png)

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728722680045-6b67f3bc-15a1-41c2-91e7-3065b8689922.png)

​![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728722680265-ca850da5-77fc-4ede-b44b-c90a57b3a1dd.png)

Users may uninstall software according to their needs; the example only demonstrates removing unneeded software and tools. The test audio files and test programs included in the file system can also be deleted to free up storage space.

1.4 After uninstalling unneeded software and tools, exit QEMU and unmount the file system, then repackage and rebuild the system; the steps are the same as in Sections 5–6 above.

## 2. Test Method

After flashing the compiled image to the development board, run `df -h` to check file system disk usage; you will see that the trimmed file system has freed up storage space, as shown below:

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1728722680518-1da078e0-634b-4057-95a6-7214a723a123.png)

## Attachments
