# OKMX8MP Linux 5.4.70 Porting tslib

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
| 14/01/2025 | V1.0 | Initial Version |

## Overview

This document describes how to port tslib on the OKMX8MP Linux 5.4.70 system.

**Note: Currently only tslib-1.21 has been cross-compiled. Other versions can follow the same procedure. For Qt applications using the framebuffer architecture, add the tslib configuration to the application.**

## 1. Preparation Before Compiling tslib

### 1.1 Downloading tslib

Download address:

```plain
https://github.com/libts/tslib/releases
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/touch/okmx8mp-linux5-4-70-porting-tslib/1719392896964_61238764_464a_4dec_8036_15be35513dac.png)

### 1.2 Copying to the Virtual Machine and Extracting

```plain
forlinx@ubuntu:~/work/tslib$ tar xvf tslib-1.21.tar.bz2
```

### 1.3 Installing Required Libraries and Tools

```plain
forlinx@ubuntu:~/work/tslib/tslib-1.21$ sudo apt-get install libtool autogen autoconf automake build-essential libgl1-mesa-dev
```

## 2. Cross-Compiling tslib

### 2.1 Configuring the Cross-Compilation Toolchain

```plain
forlinx@ubuntu:~/work/tslib/tslib-1.21$ . /opt/fsl-imx-xwayland/5.4-zeus/environment-setup-aarch64-poky-linux
```

### 2.2 Configuring configure

```plain
forlinx@ubuntu:~/work/tslib/tslib-1.21$ ./configure --host=aarch64-poky-linux --prefix=
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/touch/okmx8mp-linux5-4-70-porting-tslib/1719392897169_2e64bbce_3d5f_4886_b0d6_055185112444.png)

### 2.3 Building tslib

```plain
forlinx@ubuntu:~/work/tslib/tslib-1.21$ make & make install DESTDIR=$PWD/tmp
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/touch/okmx8mp-linux5-4-70-porting-tslib/1719392897632_ff67ec56_d336_40b7_bcc2_132d36190c0a.png)

### 2.4 Copying All Files in `tmp` to the Development Board After `make`

(1) If copying via a USB flash drive, run the command:

```plain
forlinx@ubuntu:~/work/tslib/tslib-1.21$ sudo cp -r tmp/ /media/forlinx/boot/ -Lvr
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/touch/okmx8mp-linux5-4-70-porting-tslib/1719392897839_f6eac84a_97ff_45a3_ba6a_c11614d989a8.png)

(2) Insert the USB drive into the development board, enter the USB drive directory, and run the following command:

```plain
root@OK8MP:~# cd /run/media/sda1
root@OK8MP:/run/media/sda1# cp tmp/lib/*so* -d /lib
root@OK8MP:/run/media/sda1# cp tmp/bin/* /bin
root@OK8MP:/run/media/sda1# cp tmp/etc/ts.conf -d /etc
root@OK8MP:/run/media/sda1# cp tmp/lib/ts /lib -fr
```

## 2.5 Configuring tslib Environment Variables

(1) Open `/etc/ts.conf` and locate the following line:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/touch/okmx8mp-linux5-4-70-porting-tslib/1719392898062_7509149d_d96e_42c8_a85f_5c42d7aa68b2.png)

If there is a `#` in front of `module_raw input`, remove it.

(2) Open `/etc/profile` and add the following content:

```plain
[……]

export TSLIB_TSDEVICE=/dev/input/event1
export TSLIB_CALIBFILE=/etc/pointercal
export TSLIB_CONFFILE=/etc/ts.conf
export TSLIB_PLUGINDIR=/lib/ts
export TSLIB_CONSOLEDEVICE=none
export TSLIB_FBDEVICE=/dev/fb0

umask 022
```
