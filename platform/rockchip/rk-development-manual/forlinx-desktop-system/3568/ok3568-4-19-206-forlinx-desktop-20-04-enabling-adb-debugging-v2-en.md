# OK3568 4.19.206 Forlinx Desktop 20.04 Enabling ADB Debugging (Alternate)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 31/03/2025 | V1.0 | Initial release |


## Overview

Enabling ADB debugging on Ubuntu. **Note: This method was verified on the Ubuntu 20.04 R3 image.**

## Requirements

Ubuntu does not support ADB debugging by default.

## 1. Configuration Method

**Note:** Perform the extraction steps below as the `forlinx` user. Log in as `forlinx` when the development board boots. Switching from `root` to `forlinx` to perform the verification does not work.

1. Download the attached archive and copy the extracted `adbd.tar.bz2` to `/root` on the development board.
2. Extract `adbd.tar.bz2` to the root directory, run `sync`, and reboot:

```text
forlinx@ok3568:~$ sudo tar xvf adbd.tar.bz2 -C /
./etc/
./etc/systemd/
./etc/systemd/system/
./etc/systemd/system/sysinit.target.wants/
./etc/systemd/system/sysinit.target.wants/adbd.service
tar: ./etc/systemd/system/sysinit.target.wants/adbd.service: time stamp 2024-07-19 15:51:42 is 42482375.516085044 s in the future
./usr/
tar: ./etc/systemd/system/sysinit.target.wants: time stamp 2024-07-19 15:51:42 is 42482375.504351585 s in the future
tar: ./etc/systemd/system: time stamp 2024-07-19 14:39:28 is 42478041.494064792 s in the future
tar: ./etc/systemd: time stamp 2024-07-19 14:39:28 is 42478041.485358249 s in the future
tar: ./etc: time stamp 2024-07-19 14:39:28 is 42478041.47770054 s in the future
./usr/lib/
./usr/lib/udev/
./usr/lib/udev/rules.d/
./usr/lib/udev/rules.d/61-usb.rules
./usr/lib/systemd/
tar: ./usr/lib/udev/rules.d: time stamp 2024-07-19 14:40:20 is 42478093.461274747 s in the future
tar: ./usr/lib/udev: time stamp 2024-07-19 14:40:09 is 42478082.452673496 s in the future
./usr/lib/systemd/system/
./usr/lib/systemd/system/adbd.service
./usr/bin/
tar: ./usr/lib/systemd/system: time stamp 2024-07-19 15:51:18 is 42482351.43807587 s in the future
tar: ./usr/lib/systemd: time stamp 2024-07-19 15:51:01 is 42482334.429264035 s in the future
tar: ./usr/lib: time stamp 2024-07-19 15:51:01 is 42482334.421180493 s in the future
./usr/bin/usbdevice
./usr/bin/adbd
tar: ./usr/bin: time stamp 2024-07-19 14:38:56 is 42478009.406301116 s in the future
tar: ./usr: time stamp 2024-07-19 14:40:09 is 42478082.403024533 s in the future
forlinx@ok3568:~$ sync
forlinx@ok3568:~$ sudo reboot
```
## 2. Verification

1. Install the ADB debugging tool on the PC.
2. Set the carrier board DIP switch to `off`, connect the Type-C flashing cable, and open Command Prompt.
3. Power on the development board; the ADB device should be detected and ADB debugging should work.

PC side:

```text
C:\Users\h>adb devices
List of devices attached
* daemon not running; starting now at tcp:5037
* daemon started successfully
6dfa95abfd560eb3        device


C:\Users\h>adb shell
#
# touch 1.sh
# ls
1.sh          build-bak.sh    forlinx-base.sh  mnt   rootfs  tmp
adbd.tar.bz2  build.sh        home             oem   run     userdata
apps          debian-base.sh  lib              opt   sbin    usr
bin           dev             lost+found       proc  srv     var
boot          etc             media            root  sys
```
Development board side:

![](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-4-19-206-forlinx-desktop-20-04-enabling-adb-debugging-v2-en/1743414398077_75effbe3_5fcd_4c23_bed1_401b4a5adbed.png)

## 3. Attachment

[ADB support package.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2025/zip/45534390/1743414493209-fc2b8683-3985-4d67-b9be-2d849ee1c39d.zip)
