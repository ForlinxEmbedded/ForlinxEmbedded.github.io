# OKMX8MM Linux 4.14.78 Porting Python 3.8.9

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

> **Note:** Verified on the OKMX8MM platform. Other platforms and systems may refer to it and make adjustments as needed.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 06/01/2025 | V1.0 | Initial Version |

## Overview

This document describes how to port Python 3.8.9.

+ **Note: This method works only in an Ubuntu 14.04 development environment; it will fail on Ubuntu 18.04.**

1. First obtain the source from the official Python site ([https://www.python.org/downloads/source/](https://www.python.org/downloads/source/)). Version 3.8.9 is used in this chapter.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/tool-porting-and-usage/okmx8mm-linux4-14-78-porting-python3-8-9/1719371110876_82e1777e_4f27_4c93_b6b1_a30400884f18.png)

After downloading the source, place it under `/home/forlinx` in the development environment. Extracting the archive creates the directory `Python-3.8.9`.

2. If Python 3.8 is not preinstalled in the development environment, build the x86 version of Python 3.8 first.

```plain
forlinx@ubuntu:~$ cd Python-3.8.9/
forlinx@ubuntu:~/Python-3.8.9$ mkdir build.pc
forlinx@ubuntu:~/Python-3.8.9$ cd build.pc/
forlinx@ubuntu:~/Python-3.8.9/build.pc$ ../configure --enable-optimizations
checking build system type... x86_64-pc-linux-gnu
checking host system type... x86_64-pc-linux-gnu
checking for python3.8... no
checking for python3... python3
checking for --enable-universalsdk... no
checking for --with-universal-archs... no
checking MACHDEP... "linux"
checking for gcc... gcc
checking whether the C compiler works... yes
checking for C compiler default output file name... a.out
checking for suffix of executables...
【……】
config.status: creating Makefile.pre
config.status: creating Misc/python.pc
config.status: creating Misc/python-embed.pc
config.status: creating Misc/python-config.sh
config.status: creating Modules/ld_so_aix
config.status: creating pyconfig.h
creating Modules/Setup.local
creating Makefile

forlinx@ubuntu:~/Python-3.8.9/build.pc$ make
Running code to generate profile data (this can take a while):
# First, we need to create a clean build with profile generation

# enabled.

make profile-gen-stamp
make[1]: Entering directory '/home/forlinx/Python-3.8.9/build.pc'
Building with support for profile generation:
【……】
renaming build/scripts-3.8/idle3 to build/scripts-3.8/idle3.8
renaming build/scripts-3.8/2to3 to build/scripts-3.8/2to3-3.8
gcc -pthread -c -Wno-unused-result -Wsign-compare -DNDEBUG -g -fwrapv -O3 -Wall    -std=c99 -Wextra -Wno-unused-result -Wno-unused-parameter -Wno-missing-field-initializers -Werror=implicit-function-declaration -fprofile-use -fprofile-correction -I../Include/internal -IObjects -IInclude -IPython -I. -I../Include    -DPy_BUILD_CORE -o Programs/_testembed.o ../Programs/_testembed.c
gcc -pthread     -Xlinker -export-dynamic -o Programs/_testembed Programs/_testembed.o libpython3.8.a -lcrypt -lpthread -ldl  -lutil -lm   -lm
make[1]: Leaving directory '/home/forlinx/Python-3.8.9/build.pc'
forlinx@ubuntu:~/Python-3.8.9/build.pc$ ls
build       config.status   Makefile      Misc     Objects  profile-run-stamp  pybuilddir.txt  python  python-config     python-gdb.py
config.log  libpython3.8.a  Makefile.pre  Modules  Parser   Programs           pyconfig.h      Python  python-config.py
forlinx@ubuntu:~/Python-3.8.9/build.pc$ sudo ln -s /home/forlinx/Python-3.8.9/build.pc/python /usr/bin/python
[sudo] password for forlinx:
forlinx@ubuntu:~/Python-3.8.9/build.pc$ python
Python 3.8.9 (default, Jan  3 2023, 16:30:09)
[GCC 5.4.0 20160609] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>>
```

> **Note: If creating the symbolic link produces the error shown below, another Python executable already exists in `/usr/bin` of the development environment. Delete or rename the previous one and rerun the command.**

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/tool-porting-and-usage/okmx8mm-linux4-14-78-porting-python3-8-9/1719371111088_ff005bf2_495b_4a17_afef_34bddf6d3734.png)

```plain
forlinx@ubuntu:~/Python-3.8.9/build.pc$ cd /usr/bin/
forlinx@ubuntu:/usr/bin$ sudo rm -rf python
forlinx@ubuntu:/usr/bin$ sudo ln -s /home/forlinx/Python-3.8.9/build.pc/python /usr/bin/python
forlinx@ubuntu:/usr/bin$ ls -la python
lrwxrwxrwx 1 root root 42 Jan  3 16:45 python -> /home/forlinx/Python-3.8.9/build.pc/python
```

3. Cross-compile.

```plain
forlinx@ubuntu:~/Python-3.8.9/build.pc$ cd ../
forlinx@ubuntu:~/Python-3.8.9$ mkdir build.arm
forlinx@ubuntu:~/Python-3.8.9$ cd build.arm/
forlinx@ubuntu:~/Python-3.8.9/build.arm$ . /opt/fsl-imx-xwayland/4.14-sumo/environment-setup-aarch64-poky-linux
forlinx@ubuntu:~/Python-3.8.9/build.arm$ ../configure --prefix=/home/forlinx/Python-3.8.9/mylib --build=x86_64-linux --host=aarch64-poky-linux --target=aarch64-poky-linux --enable-shared --enable-ipv6 --with-system-ffi ac_cv_file__dev_ptmx=0 ac_cv_file__dev_ptc=0 --enable-optimizations
configure: loading site script /opt/fsl-imx-xwayland/4.14-sumo/site-config-aarch64-poky-linux
checking build system type... x86_64-pc-linux-gnu
checking host system type... aarch64-poky-linux-gnu
checking for python3.8... no
checking for python3... python3
checking for python interpreter for cross build... python
checking for --enable-universalsdk... no
checking for --with-universal-archs... no
checking MACHDEP... "linux"
【……】
config.status: creating Makefile.pre
config.status: creating Misc/python.pc
config.status: creating Misc/python-embed.pc
config.status: creating Misc/python-config.sh
config.status: creating Modules/ld_so_aix
config.status: creating pyconfig.h
creating Modules/Setup.local
creating Makefile
forlinx@ubuntu:~/Python-3.8.9/build.arm$ make
Running code to generate profile data (this can take a while):
# First, we need to create a clean build with profile generation

# enabled.

make profile-gen-stamp
【……】
aarch64-poky-linux-gcc  --sysroot=/opt/fsl-imx-xwayland/4.14-sumo/sysroots/aarch64-poky-linux -Wl,-O1 -Wl,--hash-style=gnu -Wl,--as-needed -Wl,-O1 -Wl,--hash-style=gnu -Wl,--as-needed   -Xlinker -export-dynamic -o Programs/_testembed Programs/_testembed.o -L. -lpython3.8 -lcrypt -lpthread -ldl  -lpthread -lutil -lm   -lm
make[1]: Leaving directory '/home/forlinx/Python-3.8.9/build.arm'
forlinx@ubuntu:~/Python-3.8.9/build.arm$ make install
forlinx@ubuntu:~/Python-3.8.9/build.arm$ file python
python: ELF 64-bit LSB executable, ARM aarch64, version 1 (SYSV), dynamically linked, interpreter /lib/ld-linux-aarch64.so.1, for GNU/Linux 3.14.0, BuildID[sha1]=88015bae471f6952131cb6a22394fe93940841c3, not stripped
forlinx@ubuntu:~/Python-3.8.9/build.arm$ cd ../
forlinx@ubuntu:~/Python-3.8.9$ tar -cvf mylib.tar.bz2 ./mylib
```

4. After packaging, copy the archive to the development board, extract it, and enter the extracted directory:

```plain
root@okmx8mm:~# tar -vxf mylib.tar.bz2
root@okmx8mm:~# cd mylib/bin/
root@okmx8mm:~/mylib/bin#
```

5. Running it directly reports missing libraries:

```plain
root@okmx8mm:~/mylib/bin# ./python3.8
./python3.8: error while loading shared libraries: libpython3.8.so.1.0: cannot open shared object file: No such file or directory
```

Solution:

```plain
root@okmx8mm:~/mylib/bin# cd ../
root@okmx8mm:~/mylib# cp ./lib/libpython3.8.so.1.0 /usr/lib
```

It can now run normally:

```plain
root@okmx8mm:~/mylib# cd bin/
root@okmx8mm:~/mylib/bin# ./python3.8
Python 3.8.9 (default, Jan  3 2023, 08:59:01)
[GCC 7.3.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>>
```
