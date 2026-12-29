# OKMX6ULx Linux 4.1.15 Porting tcpdump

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

This document describes how to port tcpdump to the OKMX6ULL-S development board. Users can follow this document to perform the operations.

**Note: tcpdump depends on libpcap, so libpcap must be compiled first.**

## 1. Downloading the Source Code

**First download the source code of libpcap and tcpdump; the attachment contains the downloaded `libpcap-1.8.1` and `tcpdump-4.9.2` source code.**

**Download link:** [The Tcpdump Group (github.com)](https://github.com/the-tcpdump-group/)

**tcpdump official website:** [Home | TCPDUMP & LIBPCAP](https://www.tcpdump.org/)

## 2. Compiling libpcap

**Extract `libpcap-1.8.1.tar.gz` on the virtual machine:**

```text
$ tar -xvf libpcap-1.8.1.tar.gz
$ cd libpcap-1.8.1/
```

### Setting the Environment Variables

```text
$ . /opt/fsl-imx-x11/4.1.15-2.0.0/environment-setup-cortexa7hf-neon-poky-linux-gnueabi
```

**Generating the Makefile**

```text
$ ./configure --host=arm-poky-linux-gnueabi  --prefix=$PWD/__install --with-pcap=linux
```

**Compiling and installing to `__install` in the current path**

```text
$ make
$ make install
```

**Packaging**

```text
$ cd __install/
$ tar -cjvf libpcap.tar.bz2 *
```

## 3. Compiling tcpdump

**Extract `tcpdump-4.9.2.tar.gz` on the virtual machine:**

```text
$ tar -xvf tcpdump-4.9.2.tar.gz
$ cd tcpdump-4.9.2/
```

**Generating the Makefile**

```text
$ ./configure --host=arm-poky-linux-gnueabi  --prefix=$PWD/__install ac_cv_linux_vers=2
```

**Compiling and installing to `__install` in the current path**

```text
$ make
$ make install
```

**Packaging**

```text
$ cd __install/
$ tar -cjvf tcpdump.tar.bz2 *
```

## 4. Extracting on the Board

**Copy the packaged `libpcap.tar.bz2` and `tcpdump.tar.bz2` to the board and extract them:**

```text
# tar -xvf tcpdump.tar.bz2 -C /

# tar -xvf libpcap.tar.bz2 -C /

```

**Some boards already include the libpcap library, so it does not need to be added.**

## 5. Attachments

Source code:

[libpcap-1.8.1.tar.gz](https://forlinx-book.yuque.com/attachments/yuque/0/2024/gz/43558080/1726123856568-34813e6c-7746-4e4b-9b40-f0cd6051cb72.gz)

[tcpdump-4.9.2.tar.gz](https://forlinx-book.yuque.com/attachments/yuque/0/2024/gz/43558080/1726123857086-ce694b1f-b98e-461a-b46a-6d8c6cf5d659.gz)

Image:

[libpcap.tar.gz](https://forlinx-book.yuque.com/attachments/yuque/0/2024/gz/43558080/1726123919116-b278e32b-57b7-4ea4-9745-020fe35aa8ae.gz)

[tcpdump.tar.gz](https://forlinx-book.yuque.com/attachments/yuque/0/2024/gz/43558080/1726123974440-5ecb6736-0d37-4189-877b-a79fe92ff2a9.gz)
