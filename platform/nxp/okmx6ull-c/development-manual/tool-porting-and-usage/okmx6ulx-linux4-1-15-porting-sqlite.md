# OKMX6ULx Linux 4.1.15 Porting SQLite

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

This document describes how to port SQLite to the OKMX6ULL-S development board. Users can follow this document to perform the operations.

## 1. Downloading the Source Code

Download link: [https://www.sqlite.org/download.html](https://www.sqlite.org/download.html)

Taking version `sqlite-autoconf-3410200` as an example, download `sqlite-autoconf-3410200.tar.gz`.

## 2. Extracting the Source Code

```text
$ tar -xvf sqlite-autoconf-3410200.tar.gz
```

## 3. Setting the Environment Variables

```text
$ . /opt/fsl-imx-x11/4.1.15-2.0.0/environment-setup-cortexa7hf-neon-poky-linux-gnueabi
```

## 4. Cross-Compiling

```text
$ cd sqlite-autoconf-3410200/
$ ./configure --host=arm-poky-linux-gnueabi --prefix=$PWD/_install
$ make
$ make install
```

## 5. Verification

Use the `file` command to check whether SQLite was cross-compiled successfully.

```text
# file _install/bin/sqlite3

_install/bin/sqlite3: ELF 32-bit LSB executable, ARM, EABI5 version 1 (SYSV), dynamically linked, interpreter /lib/ld-linux-armhf.so.3, for GNU/Linux 2.6.32, BuildID[sha1]=b5e821a84ec54b2bd3a85af941e0a64fb4ddcc50, not stripped
```

If `ARM 32bit` is printed, cross-compilation succeeded.

## 6. Attachments

Source code:

[sqlite-autoconf-3410200.tar.gz](https://forlinx-book.yuque.com/attachments/yuque/0/2024/gz/43558080/1723112048450-acab97c6-e5a9-4481-9074-5d50289ac9a5.gz)

Image:

[sqlite.tar.gz](https://forlinx-book.yuque.com/attachments/yuque/0/2024/gz/43558080/1726123810763-2c08d7f0-c900-4d12-964c-57f0720bb001.gz)
