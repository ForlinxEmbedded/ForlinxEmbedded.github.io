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

## 1. Adding References to the Virtual Keyboard

### 1) Virtual Keyboard Storage Path

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719370748748-473eb093-99bc-4000-824c-38df6d2bf56d.png)

### 2) Opening the Source Code of the Qt Test Program

```text
vi  /work/OKT507-linux-sdk/platform/framework/auto/qt_demo/ping_test/ping_test.pro
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719368759411-04682a1d-1e09-4838-89e6-437577786105.png)

The module added in the first box: `core` is the kernel module without a GUI; `gui` includes a GUI; `core-private` provides access to private kernel components.

The second box adds header file paths, such as the keyboard header file, and exposes the keyboard header interface — a function method inside `keyboard`.

The third box adds the virtual keyboard library.

```text
vi /work/OKT507-linux-sdk/platform/framework/auto/qt_demo/ping_test/mainwindow.cpp
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719368759610-dfda5e36-1c3c-4577-932a-af3582e3a2d3.png)

## 2. Adding an Event Filter

### 1) Installing the Event Filter

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719368759806-83c18bbc-00ad-46a3-ac18-ab0712ef9729.png)

### 2) Event Filter Content

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719368760084-78275e8c-5cf0-4cda-8e76-ff08b0bd496b.png)

## II. Removing the Qt Desktop from OKT507 Linux

This manual applies to the OKT507-C Qt 5.12 + Linux 4.9.170 system. To remove the Forlinx Qt desktop, modify the boot auto-run script `autorun.sh` as follows:

1. You can modify it directly on the development board by entering `vi /etc/autorun.sh` in the terminal window.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719368760282-2c7d140d-80c1-4c91-bcbd-9d9cc52e0a92.png)

This line invokes the Qt desktop program; commenting it out disables the Qt desktop. Save and exit, then enter `sync` and reboot the board to check the result.

1. You can also modify it in the source code at the following path:

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719368760443-3c99ea4e-e581-4a66-bc41-cf865903c670.png)

The modification method is the same as on the board. Save and exit, then compile and package to generate the image; see the Build Manual for details.

## III. Setting a Qt Application to Start Automatically at Boot

To auto-start one of our test programs at boot, modify the boot auto-run script directly. To auto-start your own test program by default, first compile it with our cross-compilation toolchain and place it on the board or in the corresponding test program directory, then enable auto-start by editing the boot script. The watchdog auto-start is used as an example below:

On the OKT507-C platform, the test program paths (starting from the SDK source path `OKT507-linux-sdk`) are as follows:

- `platform/framework/auto/cmd_demo`: command-line test program source directory

- `platform/framework/auto/qt_demo`: Qt test program source directory

1. You can modify it directly on the development board by entering `vi /etc/autorun.sh` in the terminal window.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719368760620-5a9da6f2-f389-4cd1-a800-5ae1b0e335f4.png)

Comment out the content in the red box and add the application launch command at the end of the file.

1. You can also modify it in the source code at the following path:

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719368760804-af4b9dd6-d64a-4f7d-b9e5-eb29d095003b.png)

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

## Compiling the Qt Program

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719368760954-d069bb7b-c0c3-4954-ad69-73d32d75ac58.png)

Creating and compiling a Qt application is described in Chapter 4, Section 4.3.3 Qt Creator Development Example of the T507 Linux Build Manual.

## Adding Files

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

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719368761137-773c494e-825b-4c13-b2c3-deb474483d3b.png)

## Adding the Configuration File

- Create a folder in the source package:

```text
mkdir OKT507-linux-sdk/out/t507/okt507/longan/buildroot/target/usr/share/matrix-gui-2.0/apps/qt5_hel
```

- Create the `qt5_hel.desktop` file in this folder.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719368761313-f15243e6-f2ca-429d-bd13-c7d35a1c29c5.png)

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

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719368761524-29c988bc-f654-4f62-9a94-80869073c2f2.png)

Box 1 is the name displayed on the desktop.

Box 2 is the image used as the application's desktop icon.

Box 3 is the executable generated by Qt compilation.

## Compiling and Flashing

- Select the configuration

```text
forlinx@ubuntu:/nfs_rootfs/OKT507-linux-sdk$ ./build.sh config
```

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719370607101-abe01f38-d8f1-4d87-a6f6-ebb50346872b.png)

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

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719368761876-2d27afac-e77d-4c13-a696-af12def525fa.png)

- Result after adding

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719368762227-8b7cae08-880a-4714-ab7d-3feaa2ebda3a.png)​
