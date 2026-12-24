# Local System Image Upgrade on the RK Platform

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/12/2026 | V1.0 | Initial release |


## Overview

This method upgrades a development board image locally: place the target image in a fixed path on the board and run an upgrade program. Many customers require network OTA upgrades; this method can also be used as an indirect way to implement OTA.

The OK3588 Linux system includes this tool by default as `updateota`.

On OK3588 Ubuntu, the tool must be rebuilt from source.

## 1. Build the Source

Obtain the `rktoolkit` source:

![rktoolkit source package](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/general-platform-skills-knowledge/local-system-image-upgrade-on-the-rk-platform-en/1770254683545_a35fb35d_5143_425b_b11a_096abfeb2650.png)

Copy the source to the development board and run `make`:

```text
root@ok3588:~/rktoolkit#make
~~~~~~~
/root/rktoolkit/minimad.c:27:11: fatal error: mad.h: No such file or directory
   27 | # include "mad.h"
      |           ^~~~~~~
compilation terminated.
make: *** [Makefile:21: minimad] Error 1  ### This error is harmless; the update tool is generated
root@ok3588:~/rktoolkit# chmod +x update
root@ok3588:~/rktoolkit# ls
LICENSE   io    libvendor_storage.o  sample_vendor_lib    update.c     update_recv.o     vendor_storage.h
Makefile  io.c  minimad.c            sample_vendor_lib.o  update.o     vendor_storage    vendor_storage.o
debian    io.o  sample               update               update_recv  vendor_storage.c
```text
## 2. Create Symlinks

Create a `by-name` directory under `/dev/block/` and add symbolic links.

Create the directory:

```text
root@ok3588:~/rktoolkit# cd /dev/block/
root@ok3588:/dev/block# ls
179:0  179:2  179:32  179:5  179:64  179:8  254:0  7:1  7:3  7:5  7:7
179:1  179:3  179:4   179:6  179:7   1:0    7:0    7:2  7:4  7:6
root@ok3588:/dev/block# mkdir by-name
root@ok3588:/dev/block# ls
179:0  179:2  179:32  179:5  179:64  179:8  254:0  7:1  7:3  7:5  7:7
179:1  179:3  179:4   179:6  179:7   1:0    7:0    7:2  7:4  7:6  by-name
```text
Create the symlinks:

```text
root@ok3588:/dev/block# cd by-name/
root@ok3588:/dev/block/by-name# ls
root@ok3588:/dev/block/by-name# ln -s ../../mmcblk0p5 backup
root@ok3588:/dev/block/by-name# ln -s ../../mmcblk0p3 boot
root@ok3588:/dev/block/by-name# ln -s ../../mmcblk0p2 misc
root@ok3588:/dev/block/by-name# ln -s ../../mmcblk0p7 oem
root@ok3588:/dev/block/by-name# ln -s ../../mmcblk0p4 recovery
root@ok3588:/dev/block/by-name# ln -s ../../mmcblk0p6 rootfs
root@ok3588:/dev/block/by-name# ln -s ../../mmcblk0p1 uboot
root@ok3588:/dev/block/by-name# ln -s ../../mmcblk0p8 userdata
root@ok3588:/dev/block/by-name# ls
backup  boot  misc  oem  recovery  rootfs  uboot  userdata
```text
## 3. Perform the Local Firmware Upgrade

```text
root@ok3588:~# cd rktoolkit/
root@ok3588:~/rktoolkit# ./update ota /userdata/update.img
update: Rockchip Update Tool
### WriteFwData() Enter
===========================
  update recovery start
m_fwOffset = 0x00076226
fileBufferSize = 0x0453cc00
=======================================
# After running this command, the system first enters recovery mode

root@RK3588:/# [    8.327219] rk_hdmirx fdee0000.hdmirx-controller: hdmirx_cancel_cpu_limit_freq freq qos nod add
^C
root@RK3588:/# ps -ef | grep update  ## In recovery mode, an image upgrade process runs in the background
  446 root     /usr/bin/rkupdate Version 1.0 24 /userdata/update.img 0
  483 root     grep update
root@RK3588:/#

# Wait for a while

root@ok3588:/# uname -a
Linux ok3588 5.10.66-rt53-g802f9f797966-dirty #42 SMP Thu Apr 3 10:55:34 CST 2025 aarch64 GNU/Linux
```text
The example above uses the tool built from source. On a Linux system, you can run `update ota /userdata/update.img` directly. Note that the image to be upgraded must be placed in `/userdata` and must be named `update.img` (use the absolute path `/userdata/update.img` when running `./update ota /userdata/update.img`).
