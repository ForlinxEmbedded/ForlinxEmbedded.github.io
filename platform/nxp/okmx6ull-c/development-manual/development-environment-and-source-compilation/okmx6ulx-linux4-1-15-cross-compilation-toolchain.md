# OKMX6ULx Linux 4.1.15 Cross-Compilation Toolchain Description and Usage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Linux 4.1.15 operating system on the Forlinx OKMX6ULL platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/02/2022 | V1.0 | Initial Version |

## Overview

This document describes the cross-compilation toolchain on the OKMX6ULL-S development board and how to use it. Users can follow this document to perform the operations.

## 1. Introduction to the Linux 4.1.15 Cross-Compilation Toolchain

Cross-compilation toolchain:

> arm-poky-linux-gnueabi
>

The default installation path is `/opt/fsl-imx-x11/4.1.15-2.0.0`.

The command to set the environment variables is:

```text
. /opt/fsl-imx-x11/4.1.15-2.0.0/environment-setup-cortexa7hf-neon-poky-linux-gnueabi
```

View the environment setup script `environment-setup-cortexa7hf-neon-poky-linux-gnueabi`; it contains the following definitions:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx6ull-c/development-manual/development-environment-and-source-compilation/okmx6ulx-linux4-1-15-cross-compilation-toolchain/1718865401662_423b0c8a_f478_46bb_ac4e_bee3f01b99e2.png)

This script sets environment variables such as `CC`, `CXX`, `CPP`, `AS`, and `LD`; when compiling a `.c` file, you can directly use the `$CC` command.

If you compile with `arm-poky-linux-gnueabi-gcc hello.c -o hello`, an error will occur.

```text
hello.c:1:18: fatal error: stdio.h: No such file or directory
 #include<stdio.h>
                  ^
compilation terminated.
```

**Note: When cross-compiling other applications, check the definitions of `CC` and `CXX` in the Makefile. If they differ from those in the environment setup script, delete or modify them, because the Makefile resets the environment variables and causes compilation to fail.**
