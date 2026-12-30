# OKT507 Qt on Linux Application Note

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKT507-C platforms running Linux 4.9.170. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 13/03/2022 | V1.0 | Initial Version |
| 26/12/2022 | V1.1 | Adjusted the Qt application auto-start chapter and added steps for disabling the desktop. |

## Overview

This document introduces Qt testing and applications on the OKT507-C development board; users can refer to it for operation.

## I. Invoking the Virtual Keyboard on OKT507

### 1. Adding References to the Virtual Keyboard

#### 1) Virtual Keyboard Storage Path

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-qt-linux-application-note/1719370748748_473eb093_99bc_4000_824c_38df6d2bf56d.png)

#### 2) Opening the Source Code of the Qt Test Program

```text
vi  /work/OKT507-linux-sdk/platform/framework/auto/qt_demo/ping_test/ping_test.pro
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-qt-linux-application-note/1719368759411_04682a1d_1e09_4838_89e6_437577786105.png)

The module added in the first box: `core` is the kernel module without a GUI; `gui` includes a GUI; `core-private` provides access to private kernel components.

The second box adds header file paths, such as the keyboard header file, and exposes the keyboard header interface — a function method inside `keyboard`.

The third box adds the virtual keyboard library.

```text
vi /work/OKT507-linux-sdk/platform/framework/auto/qt_demo/ping_test/mainwindow.cpp
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-qt-linux-application-note/1719368759610_dfda5e36_1c3c_4577_932a_af3582e3a2d3.png)

### 2. Adding an Event Filter

#### 1) Installing the Event Filter

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-qt-linux-application-note/1719368759806_83c18bbc_00ad_46a3_ac18_ab0712ef9729.png)

#### 2) Event Filter Content

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-qt-linux-application-note/1719368760084_78275e8c_5cf0_4cda_8e76_ff08b0bd496b.png)

## II. Removing the Qt Desktop from OKT507 Linux

This manual applies to the OKT507-C Qt 5.12 + Linux 4.9.170 system. To remove the Forlinx Qt desktop, modify the boot auto-run script `autorun.sh` as follows:

1. You can modify it directly on the development board by entering `vi /etc/autorun.sh` in the terminal window.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-qt-linux-application-note/1719368760282_2c7d140d_80c1_4c91_bcbd_9d9cc52e0a92.png)

This line invokes the Qt desktop program; commenting it out disables the Qt desktop. Save and exit, then enter `sync` and reboot the board to check the result.

2. You can also modify it in the source code at the following path:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-qt-linux-application-note/1719368760443_3c99ea4e_e581_4a66_bc41_cf865903c670.png)

The modification method is the same as on the board. Save and exit, then compile and package to generate the image; see the Build Manual for details.

## III. Setting a Qt Application to Start Automatically at Boot

To auto-start one of our test programs at boot, modify the boot auto-run script directly. To auto-start your own test program by default, first compile it with our cross-compilation toolchain and place it on the board or in the corresponding test program directory, then enable auto-start by editing the boot script. The watchdog auto-start is used as an example below:

On the OKT507-C platform, the test program paths (starting from the SDK source path `OKT507-linux-sdk`) are as follows:

- `platform/framework/auto/cmd_demo`: command-line test program source directory

- `platform/framework/auto/qt_demo`: Qt test program source directory

1. You can modify it directly on the development board by entering `vi /etc/autorun.sh` in the terminal window.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-qt-linux-application-note/1719368760620_5a9da6f2_f389_4cd1_a800_5ae1b0e335f4.png)

Comment out the content in the red box and add the application launch command at the end of the file.

2. You can also modify it in the source code at the following path:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-qt-linux-application-note/1719368760804_af4b9dd6_d64a_4f7d_b9e5_eb29d095003b.png)

The modification method is the same as on the board. Save and exit, then compile and package to generate the image; see the Build Manual for details.

Note: This depends on where the test program to be auto-started is stored; make sure the test program has execute permission.

## IV. Adding a Desktop Icon for a Qt Application on OKT507

Qt executable storage path:

```text
/OKT507-linux-sdk/out/t507/okt507/longan/buildroot/target/usr/bin
```

Qt application icon storage path:

```text
/OKT507-linux-sdk/out/t507/okt507/longan/buildroot/target/usr/share/matrix-gui-2.0/apps/images/forlinx
```

### Compiling the Qt Program

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-qt-linux-application-note/1719368760954_d069bb7b_c0c3_4954_ad69_73d32d75ac58.png)

Creating and compiling a Qt application is described in Chapter 4, Section 4.3.3 Qt Creator Development Example of the T507 Linux Build Manual.

### Adding Files

- Copy the Qt executable to the target path above:

```text
/OKT507-linux-sdk/out/t507/okt507/longan/buildroot/target/usr/bin
```

- Copy the desktop icon file of the application to the kernel file path below:

```text
/OKT507-linux-sdk/out/t507/okt507/longan/buildroot/target/usr/share/matrix-gui
```

Note: the icon size is 96*96 pixels.

The image name is as follows:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-qt-linux-application-note/1719368761137_773c494e_825b_4c13_b2c3_deb474483d3b.png)

### Adding the Configuration File

- Create a folder in the source package:

```text
mkdir OKT507-linux-sdk/out/t507/okt507/longan/buildroot/target/usr/share/matrix-gui-2.0/apps/qt5_hel
```

- Create the `qt5_hel.desktop` file in this folder.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-qt-linux-application-note/1719368761313_f15243e6_f2ca_429d_bd13_c7d35a1c29c5.png)

- Add the following content to the `.desktop` file:

```text
#!/usr/bin/env xdg-open
[Desktop Entry]
Name=hel
GenericName=Demo App
Icon=/usr/share/matrix-gui-2.0/apps/images/forlinx/hel-icon.png
Exec=/usr/bin/hel
Type=Application
ProgramType=gui
Name[en_US]=qt5_hel.desktop
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-qt-linux-application-note/1719368761524_29c988bc_f654_4f62_9a94_80869073c2f2.png)

Box 1 is the name displayed on the desktop.

Box 2 is the image used as the application's desktop icon.

Box 3 is the executable generated by Qt compilation.

### Compiling and Flashing

- Select the configuration

```text
forlinx@ubuntu:/nfs_rootfs/OKT507-linux-sdk$ ./build.sh config
```

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-qt-linux-application-note/1719370607101_abe01f38_d8f1_4d87_a6f6_ebb50346872b.png)

Select 1. Linux

- Perform a full build of the source code

```text
forlinx@ubuntu:/nfs_rootfs/OKT507-linux-sdk$ ./build.sh
```

- Package the image

```text
forlinx@ubuntu:/nfs_rootfs/OKT507-linux-sdk$ ./build.sh pack
```

(See Section 4.2 of the Linux Build Manual for details.)

- Flash the generated image to the board

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-qt-linux-application-note/1719368761876_2d27afac_e77d_4c13_a696_af12def525fa.png)

- Result after adding

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-qt-linux-application-note/1719368762227_8b7cae08_880a_4714_ab7d_3feaa2ebda3a.png)​
