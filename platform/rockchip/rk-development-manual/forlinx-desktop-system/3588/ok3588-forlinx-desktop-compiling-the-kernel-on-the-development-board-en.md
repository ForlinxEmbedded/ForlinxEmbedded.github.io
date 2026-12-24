# OK3588 Forlinx Desktop Compiling the Kernel on the Development Board

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 29/04/2025 | V1.0 | Initial release |


## Overview

This manual describes how to compile the kernel source directly on the ARM development board.

**Note:** Unless necessary, cross-compilation in a virtual machine as described in the user compilation manual is still recommended.

## Requirements

Some customer driver source code checks the build environment at compile time, for example by verifying the kernel version. Reworking such a build to use cross-compilation can be cumbersome, so compiling the kernel source directly on the development board is an alternative; once compiled, the driver source can be built on the board as well.

## 1. Setting Up the Environment

- Flash the development board with the factory image from the OK3588 5.10.66 Forlinx Desktop 20.04/22.04 user materials.
- Connect the development board to the network as described in the user manual:

```text
apt update
```text
- Install the build dependencies as described in the compilation manual:

```text
apt-get install -y openssh-server vim git fakeroot git ssh make gcc libssl-dev liblz4-tool expect g++ patchelf chrpath gawk texinfo chrpath diffstat binfmt-support qemu-user-static live-build bison flex fakeroot cmake unzip device-tree-compiler python3-pip libncurses5-dev expect time build-essential kmod python3.9 libncurses* net-tools bc
```text
- Extract the SDK from the user materials, package the `kernel` source directory, and copy it to `/userdata` on the development board.
- Before extracting the packaged kernel source, synchronize the system time with the current time, for example:

```text
date -s "2024-07-13 17:53:00"
```text
- Create symlinks for the extracted kernel source and the Python tool.

Ubuntu 20.04 (5.10.66):

```text
ln -sf /userdata/kernel/ /lib/modules/5.10.66/build
ln -sf /userdata/kernel/ /lib/modules/5.10.66/source
ln /usr/bin/python3 /usr/bin/python
```text
Ubuntu 22.04 (5.10.209):

```text
root@ok3588:/lib/modules/5.10.209# ln -sf /userdata/kernel/ build
root@ok3588:/lib/modules/5.10.209# ln -sf /userdata/kernel/ source
root@ok3588:/lib/modules/5.10.209# ln /usr/bin/python3 /usr/bin/python
```text
## 2. Build Procedure

If the kernel source was cross-compiled in the virtual machine before packaging, run `make clean` first to remove the previous build artifacts and avoid interference after source modifications:

```text
make clean
```text
If the kernel source was not cross-compiled in the virtual machine beforehand, first run `make <defconfig>` to generate `.config`, then run `make` to start compiling.

### 2.1 Ubuntu 20.04 Image (Kernel 5.10.66)

Generate `.config` with `make OK3588-Linux_defconfig`, then run `make`:

```text
make OK3588-Linux_defconfig
make
```text
### 2.2 Ubuntu 22.04 Image (Kernel 5.10.209)

Generate `.config` with `make OK3588-C-linux_defconfig`, then run `make`:

```text
root@ok3588:/lib/modules/5.10.209# cd /userdata/kernel/
root@ok3588:/userdata/kernel# make OK3588-C-linux_defconfig
  HOSTCC  scripts/basic/fixdep
  HOSTCC  scripts/kconfig/conf.o
  HOSTCC  scripts/kconfig/confdata.o
  HOSTCC  scripts/kconfig/expr.o
  LEX     scripts/kconfig/lexer.lex.c
  YACC    scripts/kconfig/parser.tab.[ch]
  HOSTCC  scripts/kconfig/lexer.lex.o
  HOSTCC  scripts/kconfig/parser.tab.o
  HOSTCC  scripts/kconfig/preprocess.o
  HOSTCC  scripts/kconfig/symbol.o
  HOSTCC  scripts/kconfig/util.o
  HOSTLD  scripts/kconfig/conf
#
# configuration written to .config
#
root@ok3588:/userdata/kernel# make
```text
