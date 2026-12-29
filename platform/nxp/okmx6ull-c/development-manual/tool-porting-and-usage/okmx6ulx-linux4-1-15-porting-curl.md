# OKMX6ULx Linux 4.1.15 Porting cURL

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

This document describes how to port cURL to the OKMX6ULL-S development board. Users can follow this document to perform the operations.

**Method for Cross-Compiling cURL**

**Taking version 7.71 as an example**

## 1. Downloading the Source Code

**cURL official website:** [curl - Download](https://curl.se/download.html)

**Click "old releases" and download version 7.71.**

## 2. Extracting

**Extract on Ubuntu:**

```text
$ tar -xvf curl-7.71.0.tar.bz2
```

## 3. Generating the Makefile

**Note**: cURL calls OpenSSL, so change the following paths to the actual path of the ARM 32-bit OpenSSL build; refer to the OpenSSL application note for details.

```text
$ . /opt/fsl-imx-x11/4.1.15-2.0.0/environment-setup-cortexa7hf-neon-poky-linux-gnueabi
$ CPPFLAGS="-I/home/forlinx/work/trans/openssl -I/home/forlinx/work/trans/openssl/include"  LDFLAGS="-L/home/forlinx/work/trans/openssl/lib" LIBS="-ldl" ./configure --host=arm  --prefix=$PWD/__install
```

> **Here `--prefix` specifies installation to `__install` in the current path.**
>

## 4. Compiling and Installing

```text
$ make
$ make install
```

## 5. Packaging

```text
$ cd __install/
$ tar -cjvf curl.tar.bz2 *
```

cURL source code and image:

[curl.rar](https://forlinx-book.yuque.com/attachments/yuque/0/2024/rar/43558080/1726124299760-21558714-c11a-4bdd-88cf-73ee56699d3c.rar)
