# OK1126B 6.1.141 Buildroot Adding a User Application and Starting It at Boot

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 08/04/2026 | V1.0 | Initial release |

## Overview

This article describes how to add an application or file on OK1126B Buildroot. It applies to the OK1126B Linux 6.1.141 R1 materials. Other platforms may use this as a reference, but differences exist between platforms and customers should adapt the steps to their own use.

## 1. Adding a User Application to Buildroot

After development, customers usually need to add their own application to the system and build an image for batch flashing.

### 1.1 Method 1

Place your application in the `OK1126B-linux-source/buildroot/board/rockchip/common/base` folder. It will then be automatically packaged into the filesystem during the build.

The following example adds the watchdog test application:

```plain
forlinx@ubuntu:~/work/1126B/OK1126B-linux-source$ cp fltest_watchdog buildroot/board/rockchip/common/base/root/
forlinx@ubuntu:~/work/1126B/OK1126B-linux-source$ sync
forlinx@ubuntu:~/work/1126B/OK1126B-linux-source$ ./build.sh rootfs
```

The generated rootfs image is located in `OK1126B-linux-source/buildroot/output/rockchip_ok1126b-s/images`.

Update the image on the board and reboot; you will see the `fltest_watchdog` application under `/root`:

```plain
root@OK1126B-buildroot:~# ls /root
fltest_watchdog
```

### 1.2 Method 2

Mount `rootfs.ext2` directly and modify the files inside it.

The generated `rootfs.ext2` image is located by default in `OK1126B-linux-source/buildroot/output/rockchip_ok1126b-s/images`. Run the following commands:

```plain
forlinx@ubuntu:~/work/1126B/OK1126B-linux-source$ cd buildroot/output/rockchip_ok1126b-s/images/
forlinx@ubuntu:~/work/1126B/OK1126B-linux-source/buildroot/output/rockchip_ok1126b-s/images$ mkdir rootfs
forlinx@ubuntu:~/work/1126B/OK1126B-linux-source/buildroot/output/rockchip_ok1126b-s/images$ sudo mount rootfs.ext2 rootfs/
forlinx@ubuntu:~/work/1126B/OK1126B-linux-source/buildroot/output/rockchip_ok1126b-s/images$ sudo cp fltest_watchdog rootfs/root
forlinx@ubuntu:~/work/1126B/OK1126B-linux-source/buildroot/output/rockchip_ok1126b-s/images$ sudo umount rootfs
```

Then update the `rootfs.ext2` image on the board.

## 2. Auto-Starting an Application at Boot in Buildroot

Some customers need an application to start automatically at boot. The startup script on OK1126B is `/etc/forlinx.sh`. To auto-start an application, simply add the relevant command to `forlinx.sh`:

```shell
#! /bin/sh
# env

# user command
cd /root
./fltest_watchdog &
exit 0
```

Some startup operations may not print to the serial log; in that case, you can manually test whether the script runs:

```shell
/etc/init.d/S90autorun.sh start # Test the auto-start script
```

To build an image, follow Method 1 above to modify `OK1126B-linux-source/buildroot/board/rockchip/common/base/etc/forlinx.sh`, or follow Method 2 to mount the filesystem and modify it.

## 3. Auto-Starting a Qt Application at Boot in Buildroot

Modify `/etc/init.d/S99matrix-browser` and replace `/usr/bin/matrixUi &` with your own Qt application:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/buildroot-system/1126b/ok1126b-6-1-141-buildroot-adding-a-user-application-and-starting-it-at-boot-en/e15_04_img006.png)

To build an image, follow Method 1 above to modify `OK1126B-linux-source/buildroot/board/rockchip/common/base/etc/init.d/S99matrix-browser`, or follow Method 2 to mount the filesystem and modify it.
