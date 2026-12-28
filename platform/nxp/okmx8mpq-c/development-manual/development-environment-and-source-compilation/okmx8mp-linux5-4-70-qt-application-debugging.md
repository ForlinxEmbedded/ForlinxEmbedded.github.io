# OKMX8MP Linux 5.4.70 Qt Application Debugging

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

> **Note:** Verified on the OKMX8MP platform. Other platforms and systems may refer to it and make adjustments as needed.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 06/01/2025 | V1.0 | Initial Version |

## Overview

This document describes how to install Qt Creator in the development environment and perform remote debugging with GDB.

## 01 Testing a Qt Application in the Development Environment

### 1.1 Setting Up the Development Environment

1. Download Qt Creator from [https://download.qt.io/archive/qt/5.12/5.12.12/](https://download.qt.io/archive/qt/5.12/5.12.12/).
Download Qt Creator 5.12 in Ubuntu:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/development-environment-and-source-compilation/okmx8mp-linux5-4-70-qt-application-debugging/1719391234101_33b68406_525b_44d5_8102_1ce6e6cd9eb2.webp)

2. After the download completes, grant executable permission to the installer:

```plain
forlinx@ubuntu:~$ chmod 777 ./qt-opensource-linux-x64-5.12.12.run
```

3. Run the installation script:

```plain
forlinx@ubuntu:~$ sudo ./qt-opensource-l
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/development-environment-and-source-compilation/okmx8mp-linux5-4-70-qt-application-debugging/1719391234368_ee3e9796_a025_46dd_b08c_437430ebdc63.webp)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/development-environment-and-source-compilation/okmx8mp-linux5-4-70-qt-application-debugging/1719391234737_93c05071_67be_4963_b252_07b81509a168.webp)

4. After installation, launch Qt Creator:

```plain
forlinx@ubuntu:~$ cd /opt/Qt5.12.12/Tools/QtCreator/bin/
forlinx@ubuntu:/opt/Qt5.12.12/Tools/QtCreator/bin$ sudo ./qtcreator
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/development-environment-and-source-compilation/okmx8mp-linux5-4-70-qt-application-debugging/1719391235057_c7e4db34_8b28_4f7d_a151_ed6ddcd2b2cb.webp)

### 1.2 Configuring the Build Tools

1. Configure Kits as follows:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/development-environment-and-source-compilation/okmx8mp-linux5-4-70-qt-application-debugging/1719391235269_d2eca106_477a_4528_b710_3043471294e1.webp)

2. Select the Forlinx demo to build:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/development-environment-and-source-compilation/okmx8mp-linux5-4-70-qt-application-debugging/1719391235508_76d8740f_b7e3_4993_bb3e_c0181cc1c7ef.webp)

3. After the build completes, click Run directly:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/development-environment-and-source-compilation/okmx8mp-linux5-4-70-qt-application-debugging/1719391235788_2a2f91e1_6580_4f83_b7c0_a4e4a2410c93.webp)

4. If the following error occurs during the build:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/development-environment-and-source-compilation/okmx8mp-linux5-4-70-qt-application-debugging/1719391236167_c6c2e781_d2f9_448d_b17a_66b26cddc1db.webp)

Run the following command:

```plain
forlinx@ubuntu:/$ sudo apt install libgl1-mesa-dev
forlinx@ubuntu:/$ ln -s /usr/lib/x86_64-linux-gnu/libGLU.so.1 /usr/libGL.so
```

## 02 GDB Remote Debugging

### 2.1 Cross-Compiling the Application

GDB stands for The GNU Project Debugger and is a full-featured debugging tool under Linux. GDB supports breakpoints, single-stepping, printing variables, watching variables, inspecting registers and stack frames, and more. In Linux software development, GDB is the primary tool for debugging C and C++ programs. The OK8MP-C 5.4.70 image supports `gdbserver` by default, and the provided development environment supports `gdb` by default.

When compiling the application to debug, you **must** add the `-g` option:

```plain
forlinx@ubuntu:~$ $CC -g test_bug.c -o test_bug
```

Copy `test_bug` to the `/` directory of the development board and debug it there.

### 2.2 Remote Debugging

1. Set the IP address and port number of the development board:

```plain
root@OK8MP:~# ifconfig eth0 192.168.0.232
root@OK8MP:~# gdbserver 192.168.0.232:2345 test_bug
Process /home/root/test_bug created; pid = 1356
Listening on port 2345
```

1. Set the virtual machine to bridged mode, assign an IP address in the same subnet, and make sure the board IP can be pinged.
2. Select the program to debug on the virtual machine side:

```plain
forlinx@ubuntu:~$ aarch64-poky-linux-gdb test_bug
GNU gdb (GDB) 8.3.1
Copyright (C) 2019 Free Software Foundation, Inc.
License GPLv3+: GNU GPL version 3 or later <http://gnu.org/licenses/gpl.html>
This is free software: you are free to change and redistribute it.
There is NO WARRANTY, to the extent permitted by law.
Type "show copying" and "show warranty" for details.
This GDB was configured as "--host=x86_64-pokysdk-linux --target=aarch64-poky-linux".
Type "show configuration" for configuration details.
For bug reporting instructions, please see:
<http://www.gnu.org/software/gdb/bugs/>.
Find the GDB manual and other documentation resources online at:
    <http://www.gnu.org/software/gdb/documentation/>.

For help, type "help".
Type "apropos word" to search for commands related to "word"...
Reading symbols from test_bug...
(gdb)
```

3. Connect to the development board:

```plain
(gdb) target remote 192.168.0.232:2345
Remote debugging using 192.168.0.232:2345
Reading /lib/ld-linux-aarch64.so.1 from remote target...
warning: File transfers from remote targets can be slow. Use "set sysroot" to access files locally instead.
Reading /lib/ld-linux-aarch64.so.1 from remote target...
Reading symbols from target:/lib/ld-linux-aarch64.so.1...
Reading /lib/ld-2.30.so from remote target...
Reading /lib/.debug/ld-2.30.so from remote target...
Reading /lib/.debug/ld-2.30.so from remote target...
Reading symbols from target:/lib/.debug/ld-2.30.so...
0x0000fffff7fcf080 in _start () from target:/lib/ld-linux-aarch64.so.1
(gdb)
```

4. List the code:

```plain
(gdb) l
12	}
13
14	void A(int *p)
15	{
16	    B(p);
17	}
18
19	void A2(int *p)
20	{
21	    C(p);
(gdb)
```

You can now debug as needed.

1. Common commands:

(1) `l` (lowercase L): list the source code;

(2) `break main`: set a breakpoint at `main`;

    `break test_debug.c:11`: set a breakpoint at line 11 of `test_debug.c`;

(3) `c`: continue running to the breakpoint;

(4) `step`: single-step (enters functions);

(5) `next`: single-step without entering functions;

(6) `print a`: print the value of variable `a`;

(7) `quit`: exit; entering this command also exits `gdbserver` on the board.
