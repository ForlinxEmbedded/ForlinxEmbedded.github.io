# OKMX8MP Linux 5.4.70 Porting the zlib Library

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

> **Note:** Verified on the OKMX8MM platform. The OKMX8MP platform can be adapted by reference; other platforms and systems may refer to it and make adjustments as needed.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 06/01/2025 | V1.0 | Initial Version |

## Overview

This document describes how to cross-compile the zlib library in the development environment.

**Note: Different libraries are ported in different ways; zlib is used as an example here.**

1. Set up the environment variables:

```plain
forlinx@ubuntu:~/test$ . /opt/fsl-imx-xwayland/5.4-zeus/environment-setup-aarch64-poky-linux
```

2. Extract the zlib archive:

```plain
forlinx@ubuntu:~/test$ tar xvf zlib-1.2.11.tar.gz
zlib-1.2.11/
zlib-1.2.11/adler32.c
zlib-1.2.11/amiga/
zlib-1.2.11/ChangeLog
zlib-1.2.11/CMakeLists.txt
zlib-1.2.11/compress.c
zlib-1.2.11/configure
zlib-1.2.11/contrib/
zlib-1.2.11/crc32.c
zlib-1.2.11/crc32.h
zlib-1.2.11/deflate.c
zlib-1.2.11/deflate.h
[……]
```

3. Enter the extracted directory and build the source:

```plain
forlinx@ubuntu:~/test$ cd zlib-1.2.11/
forlinx@ubuntu:~/test/zlib-1.2.11$ ./configure --prefix=/home/forlinx/test/test/zlib
Checking for shared library support...
Building shared library libz.so.1.2.11 with aarch64-poky-linux-gcc -mcpu=cortex-a53+crc+crypto -fstack-protector-strong -D_FORTIFY_SOURCE=2 -Wformat -Wformat-security -Werror=format-security --sysroot=/opt/fsl-imx-xwayland/5.4-zeus/sysroots/aarch64-poky-linux.
Checking for size_t... Yes.
Checking for off64_t... Yes.
Checking for fseeko... Yes.
Checking for strerror... Yes.
Checking for unistd.h... Yes.
Checking for stdarg.h... Yes.
Checking whether to use vs[n]printf() or s[n]printf()... using vs[n]printf().
Checking for vsnprintf() in stdio.h... Yes.
Checking for return value of vsnprintf()... Yes.
Checking for attribute(visibility) support... Yes.
forlinx@ubuntu:~/test/zlib-1.2.11$ make
aarch64-poky-linux-gcc  -mcpu=cortex-a53+crc+crypto -fstack-protector-strong  -D_FORTIFY_SOURCE=2 -Wformat -Wformat-security -Werror=format-security --sysroot=/opt/fsl-imx-xwayland/5.4-zeus/sysroots/aarch64-poky-linux -O2 -pipe -g -feliminate-unused-debug-types  -D_LARGEFILE64_SOURCE=1 -DHAVE_HIDDEN -I. -c -o example.o test/example.c
aarch64-poky-linux-gcc  -mcpu=cortex-a53+crc+crypto -fstack-protector-strong  -D_FORTIFY_SOURCE=2 -Wformat -Wformat-security -Werror=format-security --sysroot=/opt/fsl-imx-xwayland/5.4-zeus/sysroots/aarch64-poky-linux -O2 -pipe -g -feliminate-unused-debug-types  -D_LARGEFILE64_SOURCE=1 -DHAVE_HIDDEN  -c -o adler32.o adler32.c
[……]
forlinx@ubuntu:~/test/zlib-1.2.11$ make install
rm -f /home/forlinx/test/test/zlib/lib/libz.a
cp libz.a /home/forlinx/test/test/zlib/lib
chmod 644 /home/forlinx/test/test/zlib/lib/libz.a
cp libz.so.1.2.11 /home/forlinx/test/test/zlib/lib
chmod 755 /home/forlinx/test/test/zlib/lib/libz.so.1.2.11
rm -f /home/forlinx/test/test/zlib/share/man/man3/zlib.3
cp zlib.3 /home/forlinx/test/test/zlib/share/man/man3
chmod 644 /home/forlinx/test/test/zlib/share/man/man3/zlib.3
rm -f /home/forlinx/test/test/zlib/lib/pkgconfig/zlib.pc
cp zlib.pc /home/forlinx/test/test/zlib/lib/pkgconfig
chmod 644 /home/forlinx/test/test/zlib/lib/pkgconfig/zlib.pc
rm -f /home/forlinx/test/test/zlib/include/zlib.h /home/forlinx/test/test/zlib/include/zconf.h
cp zlib.h zconf.h /home/forlinx/test/test/zlib/include
chmod 644 /home/forlinx/test/test/zlib/include/zlib.h /home/forlinx/test/test/zlib/include/zconf.h
forlinx@ubuntu:~/test/zlib-1.2.11$
```
