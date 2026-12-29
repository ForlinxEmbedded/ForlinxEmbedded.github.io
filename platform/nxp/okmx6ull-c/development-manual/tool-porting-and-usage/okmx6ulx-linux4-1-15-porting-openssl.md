# OKMX6ULx Linux 4.1.15 Porting OpenSSL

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
| 08/08/2024 | V1.0 | Initial Version |

## Overview

This document describes how to port OpenSSL to the OKMX6ULL-S development board. Users can follow this document to perform the operations.

## 1. Downloading the Source Code

The version provided in the archive is `openssl-1.1.1c`. Download address: [https://www.openssl.org/source/old/1.1.1/](https://www.openssl.org/source/old/1.1.1/)

Copy the source code to Ubuntu and extract it:

```text
$ tar -xvf openssl-1.1.1c.tar.gz
```

## 2. Entering the Directory and Running ./Configure to Generate the Makefile

```text
$ cd openssl-1.1.1c/

$./Configure linux-armv4 no-asm shared --prefix=$(pwd)/__install
```

> `no-asm`: does not use assembly code to accelerate compilation during cross-compilation, because its assembly code does not support the ARM format.
>

> `shared`: generates shared libraries.
>

> `--prefix`: specifies the installation directory path after `make install`; if not specified, it defaults to the `OPENSSLDIR` directory (`/usr/local/ssl`).
>

## 3. Modifying the Makefile

Open the Makefile:

```text
$ vi Makefile
```

Modify the following content:

Change `PLATFORM` to `linux-armv7`.

```text
PLATFORM=linux-armv7
```

Remove `-m64` from `CNF_CFLAGS` and `CNF_CXXFLAGS`.

```text
CNF_CFLAGS=-pthread
CNF_CXXFLAGS=-std=c++11 -pthread
```

Comment out the following variables with `#`:

```text
#CROSS_COMPILE=
#CC=$(CROSS_COMPILE)gcc
#CXX=$(CROSS_COMPILE)g++
...
#MAKEDEPEND=$(CROSS_COMPILE)gcc
...
#AR=$(CROSS_COMPILE)ar
...
#RANLIB=$(CROSS_COMPILE)ranlib
#RC= $(CROSS_COMPILE)windres
```

## 4. Setting the Environment Variables

```text
$ . /opt/fsl-imx-x11/4.1.15-2.0.0/environment-setup-cortexa7hf-neon-poky-linux-gnueabi
```

## 5. Compiling and Installing

```text
$ make
$ make install
```

## 6. Packaging

```text
$ cd __install
$ tar -cjvf openssl.tar.bz2 *
```

## 7. Extracting

Copy the package created above to the board and run the following command to extract it to the root directory:

```text
$ tar -xvf openssl.tar.bz2 -C /
```

## 8. Attachments

Source code:

[openssl-1.1.1c.tar.gz](https://forlinx-book.yuque.com/attachments/yuque/0/2024/gz/43558080/1726122935509-b6121276-5832-4f8d-8826-08c55789fb3d.gz)
