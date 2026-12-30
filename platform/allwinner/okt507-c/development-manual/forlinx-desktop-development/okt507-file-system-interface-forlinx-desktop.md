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

### 1. Extracting the File System

First locate the directory containing the file system in the `OKT507-desktop-release` source code, then extract the file system archive at the following path:

OKT507-desktop-release/ubuntu

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-file-system-interface-forlinx-desktop/1728722675391_02b57c36_33c8_46fe_b829_29ff4ec02e82.png)

After extraction, you can see the file system directory `OKT507-linux-ubuntu`; entering it shows the following folders:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-file-system-interface-forlinx-desktop/1728722675642_5b213b94_fc42_41d9_bd2a_8f46d4e64d9f.png)

### 2. Installing QEMU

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

### 3. Modifying the Configuration

1) Copy QEMU's `qemu-arm-static` to the file system directory `OKT507-linux-ubuntu`, as shown below:

```text
sudo cp /usr/bin/qemu-arm-static usr/bin/
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-file-system-interface-forlinx-desktop/1728722675844_df03eeed_52ea_4622_a7d5_c02b117af380.png)

2) Copy the PC host's DNS configuration, since the network will be needed when installing programs:

```text
sudo cp -b /etc/resolv.conf  etc/resolv.conf
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-file-system-interface-forlinx-desktop/1728722676065_1bf9c6d1_4a15_44a8_9d17_b2261724a729.png)

3) Modify the download sources.

```text
sudo vim etc/apt/sources.list
```

Add:

```text
deb http://ports.ubuntu.com/ubuntu-ports/ xenial main universe
deb-src http://ports.ubuntu.com/ubuntu-ports/ xenial main universe
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-file-system-interface-forlinx-desktop/1728722676330_f7712601_036e_43be_93ab_1caf1a99ee02.png)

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

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-file-system-interface-forlinx-desktop/1728722676614_8c449f8a_75a2_4546_a6d0_97db572936f9.png)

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

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-file-system-interface-forlinx-desktop/1728722676859_67e3c800_7095_40a8_9964_d7ce1d4f85a0.png)

3) After installation, enter `exit` to leave QEMU.

4) Run `ch-mount.sh` with the `-u` parameter to unmount the file system; a successful unmount prints the following:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-file-system-interface-forlinx-desktop/1728722677088_28083c99_e238_4fd5_9202_106f5748898b.png)

**Note: Exiting with `exit` only leaves the QEMU emulator; it does not unmount the file system. Be sure to run the script to unmount it.**

### 6. Packaging the File System

1) After completing the steps above, compress all files in the current folder with `tar` and name the archive `OKT507-linux-ubuntu.tar.gz`, as shown below:

```text
sudo tar -cvzf OKT507-linux-ubuntu.tar.gz ./*
```

2) After compression, grant appropriate permissions to the file system archive `OKT507-linux-ubuntu.tar.gz`, as shown below:

```text
sudo chmod a+w OKT507-linux-ubuntu.tar.gz
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-file-system-interface-forlinx-desktop/1728722677325_48868a31_e627_4263_8e76_862537675162.png)

3) Replace the old file system archive in the parent directory with the newly created archive.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-file-system-interface-forlinx-desktop/1728722677531_72960903_7cbd_4b16_9866_7c886c98e2aa.png)

4) Rebuild and package to generate a new image and flash it to the development board.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-file-system-interface-forlinx-desktop/1728722677853_68b39b43_366e_43fc_8f3d_373b5b7ca33d.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-file-system-interface-forlinx-desktop/1728722678205_6aa28c8e_ff38_434f_8a67_6968d492e9b4.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-file-system-interface-forlinx-desktop/1728722678574_030b15d6_41c1_4473_9592_1a3e2d7cc5bf.png)

### 7. Test Method

After flashing to the board, start `minicom` in the terminal to verify that it was installed, as shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-file-system-interface-forlinx-desktop/1728722678845_8e0c25dd_4c02_4594_bad2_91df717542f4.png)

As shown in the red box above, `minicom` was launched from the terminal, confirming that it was installed successfully in QEMU. This completes Ubuntu file system customization. With this method you can customize a file system to your needs, install required software, or uninstall factory software you do not need in the same way, reducing workload and facilitating mass production.

## II. Trimming the File System

Trimming the file system means uninstalling pre-installed software to free up storage space. Because the preparatory steps for trimming are the same as for adding software to the file system, refer to Sections 1–4 above if anything is unclear before trimming.

### 1. Uninstalling Software

1.1 Enter `dpkg --list` and press Enter; the terminal outputs the list of all software installed on your system.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-file-system-interface-forlinx-desktop/1728722679145_dd38a7fc_e968_4cf5_8253_619626293e4d.png)

1.2 Find the name of the software to uninstall in the terminal; the list is sorted alphabetically.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-file-system-interface-forlinx-desktop/1728722679462_6d345d1d_0da1_40dd_95a2_1ad2b2c8fb24.png)

1.3 Use `apt-get remove` to uninstall unneeded software as required. Firefox, Git, and QtCreate are used as examples below:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-file-system-interface-forlinx-desktop/1728722679792_07bd375b_cb5e_4511_a458_e7296da4e681.png)

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-file-system-interface-forlinx-desktop/1728722680045_6b67f3bc_15a1_41c2_91e7_3065b8689922.png)

​![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-file-system-interface-forlinx-desktop/1728722680265_ca850da5_77fc_4ede_b44b_c90a57b3a1dd.png)

Users may uninstall software according to their needs; the example only demonstrates removing unneeded software and tools. The test audio files and test programs included in the file system can also be deleted to free up storage space.

1.4 After uninstalling unneeded software and tools, exit QEMU and unmount the file system, then repackage and rebuild the system; the steps are the same as in Sections 5–6 above.

### 2. Test Method

After flashing the compiled image to the development board, run `df -h` to check file system disk usage; you will see that the trimmed file system has freed up storage space, as shown below:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-file-system-interface-forlinx-desktop/1728722680518_1da078e0_634b_4057_95a6_7214a723a123.png)

## Attachments
