# OKMX9352 Linux 6.1.36 Porting tcpdump

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Linux 6.1.36 operating system on the Forlinx OKMX93xx series platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 27/09/2024 | V1.0 | Initial Version |

## Overview

This document describes how to port `tcpdump` to the OKMX93xx series development board.

`tcpdump` depends on `libpcap`, so `libpcap` must be compiled first.

## 1. Download the Source Code

Download the source code for `libpcap` and `tcpdump`; the latest versions used here are `tcpdump-4.99.5.tar.xz` and `libpcap-1.10.5.tar.xz`.

Download link: [The Tcpdump Group (GitHub)](https://github.com/the-tcpdump-group/)

Official website: [Home | TCPDUMP & LIBPCAP](https://www.tcpdump.org/)

## 2. Compile libpcap

Extract `libpcap-1.10.5.tar.xz` on the virtual machine:

```plain
$ tar -xvf libpcap-1.10.5.tar.xz
$ cd libpcap-1.10.5/
```

Set up the cross-compilation environment variables and generate the Makefile:

```plain
$ . /opt/fsl-imx-xwayland/6.1-mickledore/environment-setup-armv8a-poky-linux
$ ./configure --host=aarch64-poky-linux --prefix=$PWD/__install --with-pcap=linux
```

Compile and install into `__install` in the current directory:

```plain
$ make
$ make install
```

Package the result:

```plain
$ cd __install/
$ tar -cjvf libpcap.tar.bz2 *
```

## 3. Compile tcpdump

Extract `tcpdump-4.99.5.tar.xz` on the virtual machine:

```plain
$ tar -xvf tcpdump-4.99.5.tar.xz
$ cd tcpdump-4.99.5/
```

Generate the Makefile:

```plain
$ . /opt/fsl-imx-xwayland/6.1-mickledore/environment-setup-armv8a-poky-linux
$ ./configure --host=aarch64-poky-linux --prefix=$PWD/__install ac_cv_linux_vers=2
```

Compile and install into `__install` in the current directory:

```plain
$ make
$ make install
```

Package the result:

```plain
$ cd __install/
$ tar -cjvf tcpdump.tar.bz2 *
```

## 4. Extract on the Board

Copy the packaged `libpcap.tar.bz2` and `tcpdump.tar.bz2` to the board and extract them:

```plain
# tar -xvf tcpdump.tar.bz2 -C /
# tar -xvf libpcap.tar.bz2 -C /
```

Some boards already include the `libpcap` library, in which case it does not need to be added.

[Source Code.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2024/zip/22794272/1726122611267-eb648b5d-c921-4643-b755-b8a253d9eaf0.zip)

[Images.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2024/zip/22794272/1726122623779-548d3e7a-a84c-4282-b29c-6abdaeb09fee.zip)
