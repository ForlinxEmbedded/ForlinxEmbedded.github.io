# OKMX6ULx Linux 4.1.15 Porting the NTP Server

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

This document describes how to port the NTP server to the OKMX6ULL-S development board. Users can follow this document to perform the operations.

**Note:** The NTP server depends on OpenSSL, so OpenSSL must be ported first.

## 1. Downloading the Source Code

Download address: [Index of /ntp (macports.org)](http://distfiles.macports.org/ntp/)

## 2. Adding Libraries to the Cross-Compilation Toolchain

Place **libssp_nonshared.tar.bz2** from the archive into the cross-compilation path on Ubuntu and extract it:

```text
$ sudo tar -xvf libssp_nonshared.tar.bz2 -C /opt/fsl-imx-x11/4.1.15-2.0.0/sysroots/cortexa7hf-neon-poky-linux-gnueabi/lib/
```

## 3. Setting the Environment Variables

```text
$ . /opt/fsl-imx-x11/4.1.15-2.0.0/environment-setup-cortexa7hf-neon-poky-linux-gnueabi
```

## 4. Generating the Makefile

```text
$ ./configure --prefix=$PWD/install --exec-prefix=$PWD/__install --host=arm-poky-linux-gnueabi --with-yielding-select=yes
```

## 5. Compiling and Installing

```text
$ make
$ make install
```

## 6. Packaging

```text
$ cd __install/
$ tar -cjvf ntp.tar.bz2 *
```

## 7. Extracting

Copy the package created above to the board and run the following command to extract it to the root directory:

```text
$ tar -xvf ntp.tar.bz2 -C /
```

## 8. Client Usage

Make sure the development board can access the public network, then use the following command to synchronize the time:

```text
$ root@fl-imx6ull:~# ntpdate cn.pool.ntp.org
21 Jan 03:17:20 ntpdate[695]: step time server 84.16.73.33 offset 1695290.019374 sec
root@fl-imx6ull:~# date
$ Thu Jan 21 03:20:44 UTC 2021
```

## 9. Server Usage

Create an `ntp.conf` configuration file in the `/etc` directory with the following content:

```text
#restrict default nomodify notrap noquery
restrict 127.0.0.1
restrict 172.16.0.172 mask 255.255.0.0 nomodify notrap
server  127.127.1.0        # local clock
fudge   127.127.1.0  stratum 5
driftfile /var/lib/ntp/drift
broadcastdelay   0.008
keys                     /etc/ntp/keys
```

> The third line must be replaced with the IP address of the development board.
>

Run `ntpd`:

```text
$ ntpd &
```

Keep the server and client on the same subnet; the client can obtain time from the server using the following command:

```text
$ ntpdate 172.16.0.172
```

## 10. Attachments

Source code:

[ntp-4.2.8p15.tar.gz](https://forlinx-book.yuque.com/attachments/yuque/0/2024/gz/43558080/1726124014772-eee025e1-88a1-4a2f-afaa-97eed79b8152.gz)

Libraries used:

[libssp_nonshared.tar.gz](https://forlinx-book.yuque.com/attachments/yuque/0/2024/gz/43558080/1726124111411-eea8d61b-bff8-4c09-96e3-f93adb82fd4c.gz)

Image:

[ntpdate.tar.gz](https://forlinx-book.yuque.com/attachments/yuque/0/2024/gz/43558080/1726124170823-06757e54-a1fe-4452-b3db-95cbe07192fa.gz)
