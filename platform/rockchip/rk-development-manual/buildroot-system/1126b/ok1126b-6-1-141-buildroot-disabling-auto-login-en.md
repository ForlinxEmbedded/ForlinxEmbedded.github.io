# OK1126B 6.1.141 Buildroot Disabling Auto-Login

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 13/04/2026 | V1.0 | Initial release |

## Overview

This article describes how to disable auto-login on OK1126B. It applies to the OK1126B Linux 6.1.141 R1 materials. Other platforms may use this as a reference, but differences exist between platforms and customers should adapt the steps to their own use.

## 1. Introduction

Auto-login is enabled by default on OK1126B. If you need to disable it, refer to the following method.

## 2. Modification Method

### 2.1 Modifying on the Command Line

1. Edit `/usr/lib/systemd/system/serial-getty@.service` so that it contains:

```ini
......
[Service]
# The '-o' option value tells agetty to replace 'login' arguments with an
# option to preserve environment (-p), followed by '--' for safety, and then
# the entered username.
#ExecStart=-/sbin/agetty -o '-p -- \\u' --keep-baud 115200,57600,38400,9600 - $TERM
ExecStart=-/sbin/agetty --keep-baud 115200,57600,38400,9600 - $TERM
Type=idle
Restart=always
UtmpIdentifier=%I
StandardInput=tty
StandardOutput=tty
TTYPath=/dev/%I
......
```

Remove `--autologin root` from the `ExecStart` parameter.

2. Set a password:

```plain
root@OK1126B-buildroot:~# passwd
Changing password for root
New password:
Bad password: too short
Retype password:
passwd: password for root changed by root
```

Note: you must set a password; otherwise you will not be able to log in.

3. Run the following commands to reload the service, or reboot the board directly:

```plain
root@OK1126B-buildroot:~# systemctl daemon-reload
root@OK1126B-buildroot:~# systemctl restart serial-getty@ttyFIQ0.service
```

### 2.2 Building a Filesystem Image

Mount the generated `rootfs.ext2`, and copy the modified `serial-getty@ttyFIQ0.service`, `/etc/passwd`, and `/etc/shadow` into it. The generated `rootfs.ext2` image is located by default in `OK1126B-linux-source/buildroot/output/rockchip_ok1126b-s/images`:

```plain
forlinx@ubuntu:~/work/1126B/OK1126B-linux-source$ cd buildroot/output/rockchip_ok1126b-s/images/
forlinx@ubuntu:~/work/1126B/OK1126B-linux-source/buildroot/output/rockchip_ok1126b-s/images$ mkdir rootfs
forlinx@ubuntu:~/work/1126B/OK1126B-linux-source/buildroot/output/rockchip_ok1126b-s/images$ sudo mount rootfs.ext2 rootfs/
forlinx@ubuntu:~/work/1126B/OK1126B-linux-source/buildroot/output/rockchip_ok1126b-s/images$ sudo cp serial-getty@ttyFIQ0.service rootfs/usr/lib/systemd/system/
forlinx@ubuntu:~/work/1126B/OK1126B-linux-source/buildroot/output/rockchip_ok1126b-s/images$ sudo cp passwd rootfs/etc
forlinx@ubuntu:~/work/1126B/OK1126B-linux-source/buildroot/output/rockchip_ok1126b-s/images$ sudo cp shadow rootfs/etc
forlinx@ubuntu:~/work/1126B/OK1126B-linux-source/buildroot/output/rockchip_ok1126b-s/images$ sudo umount rootfs
```
