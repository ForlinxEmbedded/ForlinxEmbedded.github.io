# OKMX6ULx Linux 4.1.15 Remote Desktop Display via VNC

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document applies to the Forlinx OKMX6ULx / OKMX6ULL series development boards running Linux 4.1.15. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/02/2022 | V1.0 | Initial Version |

## Overview

This document describes how to use this feature on the Forlinx OKMX6ULx Linux 4.1.15 Remote Desktop Display via VNC development board. Users can follow the steps below.

### I. Using x11vnc as the Server on the Development Board

## 1. Cross-Compiling x11vnc

### 1.1 Downloading the Source Code

Source download link: [LibVNCServer - Browse /x11vnc at SourceForge.net](https://sourceforge.net/projects/libvncserver/files/x11vnc/)

[http://x11vnc.sourceforge.net/dev/x11vnc-0.9.14-dev.tar.gz](http://x11vnc.sourceforge.net/dev/x11vnc-0.9.14-dev.tar.gz)

The version used here is 0.9.14.

### 1.2 Cross-Compilation

1. Extract the downloaded `x11vnc-0.9.14-dev.tar.gz` archive in the development environment.

```text
$ tar -xvf x11vnc-0.9.14-dev.tar.gz
$ cd x11vnc-0.9.14/
```

2. Set up the cross-compilation environment variables and compile:

```text
$ . /opt/fsl-imx-x11/4.1.15-2.0.0/environment-setup-cortexa7hf-neon-poky-linux-gnueabi
$ ./configure --prefix=$PWD/_install --host=arm-poky-linux-gnueabi
$ make
$ make install
```

Here `--prefix` specifies the installation path; after `make install` completes, the compiled files are placed in the path specified by `--prefix`.

3. Package the image:

```text
$ cd _intsall
$ tar -cjvf x11vnc.tar.bz2 *
```

[x11vnc.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/67773916/1792139219560-9a066fce-fe3e-4fdb-a2d6-bba0a4cf2739.zip)

## 2. Testing

Copy the image package created in the previous step to the board and extract it to the root directory:

```text
# tar -xvf x11vnc.tar.bz2 -C /

```

Run the `x11vnc` command to start the service:

```text
# x11vnc &

[1] 802
```

Install the VNC-Viewer client on Windows. Download link: [Download VNC Viewer by RealVNC®](https://www.realvnc.com/en/connect/download/viewer/?lai_vid=AX9nNpEA0INy8&lai_sr=5-9&lai_sl=l)

Connect the board and the PC with an Ethernet cable and make sure they can ping each other.

Open VNC-Viewer on the PC and enter the board's IP address; the PC displays the board's screen, as shown below.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/tool-porting-and-usage/okmx6ulx-linux4-1-15-vnc-remote-desktop/1742778305801_9e1d2631_1ae3_4add_b411_b887a8504afe.png)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/tool-porting-and-usage/okmx6ulx-linux4-1-15-vnc-remote-desktop/1742778027633_ec9286c2_327f_4202_9887_528df1356155.png)
