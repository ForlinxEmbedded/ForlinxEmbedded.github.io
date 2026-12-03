# Application Porting Cases and Methods_Linux6.1.99

Document classification: □ Top secret □ Secret □ Internal information ■ Open                                                                                                              

## Copyright 

The copyright of this manual belongs to Baoding Forlinx Embedded Technology Co., Ltd. Without the written permission of our company, no organizations or individuals have the right to copy, distribute, or reproduce any part of this manual in any form, and violators will be held legally responsible.   
Forlinx adheres to copyrights of all graphics and texts used in all publications in original or license-free forms.  
The drivers and utilities used for the components are subject to the copyrights of the respective manufacturers. The license conditions of the respective manufacturer are to be adhered to. Related license expenses for the operating system and applications should be calculated/declared separately by the related party or its representatives.

## 1. OpenSSL Porting

**Program Information**

- OpenSSL version: `openssl-1.1.1c.tar.gz`
- Cross compiler: `arm-buildroot-linux-gnueabihf-gcc`
- Hardware: FCU1501

### 1.1 Porting Procedure

**Step 1: Download the source code**

Download OpenSSL 1.1.1 source archives from:

<https://www.openssl.org/source/old/1.1.1/>

**Step 2: Configure the build**

In the source directory, run:

```bash
./config no-asm shared --prefix=$(pwd)/__install
```

- `no-asm` disables assembly code. This avoids unsupported assembly formats during cross compilation.
- `shared` generates shared libraries.
- `--prefix` defines the installation directory produced by `make install`. If omitted, the default is `/usr/local/ssl`.

**Step 3: Modify the Makefile**

Set `PLATFORM` to:

```text
PLATFORM=linux-armv7
```

Remove `-m64` from `CNF_CFLAGS` and `CNF_CXXFLAGS`:

```text
CNF_CFLAGS=-pthread
CNF_CXXFLAGS=-std=c++11 -pthread
```

**Step 4: Remove direct compiler assignments**

Comment out variables that force native compiler and utility paths, including:

```text
#CROSS_COMPILE=
#CC=$(CROSS_COMPILE)gcc
#CXX=$(CROSS_COMPILE)g++
#MAKEDEPEND=$(CROSS_COMPILE)gcc
#AR=$(CROSS_COMPILE)ar
#RANLIB=$(CROSS_COMPILE)ranlib
#RC=$(CROSS_COMPILE)windres
```

**Step 5: Set up the cross-compilation toolchain**

Extract `host.tar.bz2`:

```bash
mkdir -p /home/forlinx/work/toolchain
tar xf host.tar.bz2 -C /home/forlinx/work/toolchain
cd /home/forlinx/work/toolchain/host
./relocate-sdk.sh
```

**Step 6: Initialize the environment**

```bash
source ./environment-setup
```

**Step 7: Compile**

```bash
make
```

**Step 8: Install**

```bash
make install
```

**Step 9: Deploy**

Archive the generated `__install` directory and extract it on the target root filesystem.

### 1.2 Built-in OpenSSL

OpenSSL is included in the FCU1501 Linux 6.1.99 system. Add the required configuration files and use the built-in version:

```text
root@FCU1501:/# openssl -version
OpenSSL 3.2.1 30 Jan 2024
```

## 2. OpenVPN Porting

**Program Information**

- OpenVPN version: 2.6.8
- Cross compiler: `arm-buildroot-linux-gnueabihf-gcc`
- Hardware: FCU1501

**Porting Procedure**

OpenVPN depends on the system time service (`ntpdate`), OpenSSL, PAM, LZO, and TUN support. Download a compatible source package into the cross-compilation environment. Use the OpenSSL build workflow as a reference.

After compiling, copy the generated executable to the target filesystem.

**Built-in OpenVPN**

OpenVPN is included in the FCU1501 filesystem:

```bash
root@FCU1501:/# openvpn --version
OpenVPN 2.6.8 arm-buildroot-linux-gnueabihf [SSL (OpenSSL)] [LZO] [LZ4] [EPOLL] [MH/PKTINFO] [AEAD] [DCO]
library versions: OpenSSL 3.2.1 30 Jan 2024, LZO 2.10
```

## 3. IPsec Porting

**Program Information**

- strongSwan version: 5.9.13
- Cross compiler: `arm-buildroot-linux-gnueabihf-gcc`
- Hardware: FCU1501

**Porting Procedure**

Configure the cross-compilation environment and download the strongSwan source code.

```bash
./configure --host=arm --prefix=/
make
make install
```

After installation, copy the generated executable and configuration files to the target filesystem.

**Built-in StrongSwan**

The FCU1501 image includes strongSwan for IPsec:

```bash
root@FCU1501:/# ipsec version
Linux strongSwan U5.9.13/K6.1.99+
University of Applied Sciences Rapperswil, Switzerland

root@FCU1501:/# ls /etc/ipsec.conf
/etc/ipsec.conf
```

