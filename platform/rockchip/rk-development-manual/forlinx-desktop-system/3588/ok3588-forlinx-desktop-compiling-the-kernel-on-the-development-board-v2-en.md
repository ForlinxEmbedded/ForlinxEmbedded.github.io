# OK3588 Forlinx Desktop Compiling the Kernel on the Development Board (Ubuntu 20.04/22.04)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 21/08/2025 | V1.1 | Initial release |

## Overview

Method for compiling kernel source code directly on the ARM development board. **Note: unless necessary, cross-compilation in a virtual machine as described in the user compilation manual is still recommended.**

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 29/04/2025 | V1.0 | Initial release, describing kernel compilation on Ubuntu 20.04 |
| 21/08/2025 | V1.1 | Added kernel compilation on Ubuntu 22.04 |

## Requirement

Some customer driver source code checks the build environment and matches the running kernel version during compilation. Rewriting the build configuration for cross-compilation can be cumbersome, so compiling the kernel source directly on the board is an alternative; once the kernel is built, the driver source can be compiled on the board as well.

## 1. Environment Setup

1. Flash the factory image from the OK3588 5.10.66 Forlinx Desktop 20.04/22.04 user materials onto the board.
2. Connect the board to the network as described in the user manual:

```bash
apt update
```

3. Install the build dependencies as described in the compilation manual:

```bash
apt-get install -y openssh-server vim git fakeroot git ssh make gcc libssl-dev liblz4-tool expect g++ patchelf chrpath gawk texinfo chrpath diffstat binfmt-support qemu-user-static live-build bison flex fakeroot cmake unzip device-tree-compiler python3-pip libncurses5-dev expect time build-essential kmod python3.9 libncurses* net-tools bc
```

4. Extract the SDK from the user materials, package the kernel source directory, and copy it to `/userdata` on the board.
5. Before extracting the kernel source, synchronize the system time:

```bash
date -s "2024-07-13 17:53:00"
```

6. Create the kernel symlinks and the Python tool symlink.

Ubuntu 20.04 (kernel 5.10.66):

```bash
ln -sf /userdata/kernel/ /lib/modules/5.10.66/build
ln -sf /userdata/kernel/ /lib/modules/5.10.66/source
ln /usr/bin/python3 /usr/bin/python
```

Ubuntu 22.04 (kernel 5.10.209):

```bash
root@ok3588:/lib/modules/5.10.209# ln -sf /userdata/kernel/ build
root@ok3588:/lib/modules/5.10.209# ln -sf /userdata/kernel/ source
root@ok3588:/lib/modules/5.10.209# ln /usr/bin/python3 /usr/bin/python
```

## 2. Build Procedure

If the kernel source was previously cross-compiled in a virtual machine before packaging, run `make clean` first to clear previous build artifacts and avoid interference after source modifications:

```bash
make clean
```

If the kernel source was not previously cross-compiled, run `make xxxx_defconfig` to generate `.config`, then run `make`.

1. Ubuntu 20.04 image (kernel 5.10.66): run `make OK3588-Linux_defconfig` to generate `.config`, then run `make`.

```bash
make OK3588-Linux_defconfig
make
```

2. Ubuntu 22.04 image (kernel 5.10.209): run `make OK3588-C-linux_defconfig` to generate `.config`, then run `make`.

```bash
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
```
