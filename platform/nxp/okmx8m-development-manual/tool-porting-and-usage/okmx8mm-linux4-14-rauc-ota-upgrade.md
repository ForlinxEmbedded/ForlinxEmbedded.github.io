# OKMX8MM Linux 4.14 RAUC OTA Upgrade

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
| 01/09/2025 | V1.0 | Initial Version |

## Overview

This document describes how to port RAUC on the OKMX8MM Linux 4.14 system.

## 1. Introduction

This document provides an OTA (Over-The-Air) upgrade solution based on RAUC (Robust Auto-Update Controller) for embedded Linux systems. RAUC is an open-source OTA framework developed by Pengutronix for industrial-grade devices, providing secure, reliable, and atomic firmware updates. It runs on multiple platforms, including Linux, FreeRTOS, and bare-metal environments. OTA is a technology for remotely updating embedded device firmware over wireless networks (Wi-Fi/4G/5G, etc.) without physical access, enabling firmware updates, configuration pushes, and security patches.

This document uses RAUC V0.1 (the official initial release) deployed and verified on 8mm-linux4.14.78. RAUC has since been updated to V1.14 (as of 2025-Q3); other platforms can choose a suitable version according to their kernel, glib, and OpenSSL versions. This port supports only manual upgrade and manual partition switching; if automatic upgrade is needed, add environment variables in U-Boot.

Other OTA tool: SWupdate

## 2. Configuration Requirements

Note: Only basic RAUC upgrade functionality is described here; streaming online updates, for example, are supported only in RAUC v1.7 and later.

###### Kernel version:

Verified on Linux 4.14 and later; earlier versions are unverified. For kernel builds without systemd, pass `--disable-service` when compiling RAUC.

###### Root filesystem:

RAUC places no restrictions on filesystem content, but because an A/B scheme is used, flash capacity must be at least twice the filesystem size.

## 3. Deployment

###### Installing RAUC in the development environment

```plain
~/work/project/rauc$ git clone https://github.com/rauc/rauc
~/work/project/rauc$ cd rauc
~/work/project/rauc$ git checkout v0.1
~/work/project/rauc$ ./autogen.sh
~/work/project/rauc$ ./configure
~/work/project/rauc$ make
```

###### Cross-compiling RAUC for the development board

Note: For cross-compilation, copy `json-glib` and `json-glib-native` libraries into the cross-compiler.

```plain
~/work/project/rauc$ git clone https://github.com/rauc/rauc
~/work/project/rauc$ cd rauc
~/work/project/rauc$ git checkout v0.1
~/work/project/rauc$ ./autogen.sh
~/work/project/rauc$ ./configure --host=aarch64-poky-linux-gcc
~/work/project/rauc$ make
```

###### Key files

Generate a key manually in the development environment and place it in the root filesystem source. During a RAUC upgrade, the image key is checked against the system key.

```plain
OK8MM-linux-sdk$ openssl genrsa -out autobuilder.key.pem 4096
OK8MM-linux-sdk$ 	openssl req -new -x509 -key autobuilder.key.pem -out \
  autobuilder.cert.pem -days 365   -subj "/CN=AutoBuilder OTA \
  Signing Authority/O=YourCompany/C=CN"
```

Place the generated `autobuilder.cert.pem` and `autobuilder.key.pem` key files under `/etc/rauc/` in the root filesystem.

###### bundle

Configuration file for building the update bundle.

Create the bundle configuration directory: `OK8MM-linux-sdk$: mkdir bundle`

Generate the image checksum: `OK8MM-linux-sdk/images$ sha256sum ./rootfs.ext4`

`de2f256064a0af797747c2b97505dc0b9f3df0de4f489eac731c23ae9ca9cc31`

Create the `manifest` configuration file:

```plain
OK8MM-linux-sdk/bundle$ vim manifest
[update]
compatible=Forlinx_rauc_8m
version=20250801
build=20250808

[image.rootfs]
sha256=de2f256064a0af797747c2b97505dc0b9f3df0de4f489eac731c23ae9ca9cc31
size=24117248
filename=rootfs.ext4
```

Copy the update image into the `bundle` directory:

```plain
OK8MM-linux-sdk/bundle$ cp ../images/rootfs.ext4 ./
```

###### system.conf

`system.conf` is the RAUC system configuration file, defining storage, partitions, and boot method; it is used during upgrade.

Possible paths: `/etc/rauc/system.conf`, `/run/rauc/system.conf`, `/usr/lib/rauc/system.conf`; loaded in the listed order, only the first file found is used.

Example:

```plain
[system]
compatible=Forlinx_rauc_8m
bootloader=uboot

[keyring]
path=/etc/rauc/autobuilder.cert.pem

[handlers]
#system-info=/usr/lib/rauc/info-provider.sh
#post-install=/usr/lib/rauc/postinst.sh
[slot.rootfs.0]
device=/dev/mmcblk2p2
type=ext4
bootname=system0
[slot.rootfs.1]
device=/dev/mmcblk2p4
type=ext4
bootname=system1
[artifacts.add-ons]
path=/srv/add-ons
type=trees

[log.install-log]
filename=install.log
events=install
output-format=short
```

###### Adding the `rauc.service` service to the source

RAUC upgrades require a running service to perform the upgrade automatically:

```plain
rauc
  [Unit]
	Description=Rauc Update Service
	Documentation=https://rauc.readthedocs.io
	After=dbus.service

	[Service]
	Type=dbus
	BusName=de.pengutronix.rauc
	ExecStart=/usr/bin/rauc --mount=/run/rauc service
	RuntimeDirectory=rauc
	MountFlags=slave

	systemctl enable /lib/systemd/system/rauc.service
	systemctl daemon-reload

OK8MM-linux-fs$ ln -s lib/systemd/system/rauc.service \
lib/systemd/system/sysinit.target.wants/rauc.service
```

Create the RAUC configuration file under D-Bus:

D-Bus is mainly used for atomic update control, status monitoring, and system integration;

```plain
OK8MM-linux-fs$ vim /usr/share/dbus-1/system-services/de.pengutronix.rauc.service
	[D-BUS Service]
	Name=de.pengutronix.rauc
	Exec=/usr/bin/rauc service
	User=root
	SystemdService=rauc.service

OK8MM-linux-fs$ vim /etc/dbus-1/system.d/rauc.conf
	<!DOCTYPE busconfig PUBLIC
	 "-//freedesktop//DTD D-BUS Bus Configuration 1.0//EN"
	 "http://www.freedesktop.org/standards/dbus/1.0/busconfig.dtd">
	<busconfig>
	  <policy user="root">
	    <allow own="de.pengutronix.rauc"/>
	  </policy>
	  <policy context="default">
	    <allow send_destination="de.pengutronix.rauc"/>
	  </policy>
	</busconfig>

```

After flashing the image, check whether the RAUC service has started:

```plain
root@okmx8mm:~# systemctl status rauc.service
● rauc.service - Rauc Update Service
   Loaded: loaded (/lib/systemd/system/rauc.service; static; vendor preset: ena>
   Active: active (running) since Thu 2019-06-20 10:00:14 UTC; 5h 6min ago
     Docs: https://rauc.readthedocs.io
 Main PID: 3223 (rauc)
    Tasks: 3 (limit: 1603)
   CGroup: /system.slice/rauc.service
           └─3223 /usr/bin/rauc --mount=/run/rauc service

Jun 20 10:00:13 okmx8mm systemd[1]: Starting Rauc Update Service...
Jun 20 10:00:14 okmx8mm systemd[1]: Started Rauc Update Service.

```

###### Compiling environment-variable read/write tools

RAUC upgrades require the **fw_setenv** and **fw_printenv** tools to read U-Boot environment variables from the filesystem and determine the currently mounted partition.

Comment out one line in the U-Boot `Makefile`: the default cross-compilation configuration is problematic; after commenting it out, run the environment setup in the command line and build directly.

```plain
OK8MM-linux-sdk/OK8MM-linux-uboot$ git diff
diff --git a/Makefile b/Makefile
index 225fa68..923aaf4 100644
--- a/Makefile
+++ b/Makefile
@@ -338,7 +338,7 @@ LD          = $(CROSS_COMPILE)ld.bfd
 else
 LD             = $(CROSS_COMPILE)ld
 endif
-CC             = $(CROSS_COMPILE)gcc
+#CC            = $(CROSS_COMPILE)gcc
 CPP            = $(CC) -E
 AR             = $(CROSS_COMPILE)ar
 NM             = $(CROSS_COMPILE)nm
 OK8MM-linux-sdk/OK8MM-linux-uboot$ make envtools
  CHK     include/config/uboot.release
  CHK     include/generated/version_autogenerated.h
  UPD     include/generated/version_autogenerated.h
  CHK     include/generated/timestamp_autogenerated.h
  UPD     include/generated/timestamp_autogenerated.h
  LD      tools/env/built-in.o
  HOSTCC  tools/env/fw_env_main.o
  HOSTLD  tools/env/fw_printenv
  STRIP   tools/env/fw_printenv
```

Copy `fw_printenv` into `/usr/bin/` of the root filesystem and make a copy named **fw_setenv**: `cp fw_printenv fw_setenv`

###### Creating `/etc/fw_env.config`

The filesystem reads environment variables directly from the eMMC address. The filename `fw_env.config` is fixed and must not be renamed; keep it consistent with the RAUC source.

```plain
OK8MM-linux-fs$ vim /etc/fw_env.config
/dev/mmcblk2 0x400000 0x1000
```

###### Building the update bundle

RAUC command: `rauc bundle --cert=<certfile|certurl> --key=<keyfile|keyurl> <input-dir> <bundle-name>`

Example:

```plain
OK8MM-linux-sdk$ rauc bundle --cert autobuilder.cert.pem --key autobuilder.key.pem  \
bundle/ update.raucb
OK8MM-linux-sdk$ ls update.raucb
update.raucb
```

###### RAUC update test

Prerequisite: the root filesystem partitions have been modified; refer to the OKMX8MP document [OKMX8MP-Linux5.4.70-OTA Upgrade Using Extended Partitions](https://forlinx-book.yuque.com/org-wiki-forlinx-book-vclsg5/ibgvyy/fnmsrhfem740p753?singleDoc#)

```plain
root@okmx8mm:~# rauc install /run/media/sda1/update-2025.8.4.raucb -d
Domains: 'rauc'
(rauc:4425): rauc-DEBUG: install started
(rauc:4425): rauc-DEBUG: input bundle: /run/media/sda1/update-2025.8.4.raucb
trying to contact rauc service
rauc-Message: installing /run/media/sda1/update-2025.8.4.raucb: installing
[20155.868460] EXT4-fs (mmcblk2p4): VFS: Can't find ext4 filesystem
[20271.742672] EXT4-fs (mmcblk2p4): mounted filesystem with ordered data mode. Opts: (null)
rauc-Message: installing /run/media/sda1/update-2025.8.4.raucb: idle
installing `/run/media/sda1/update-2025.8.4.raucb` succeeded
root@okmx8mm:~# sync
```

To switch the boot partition manually: enter the U-Boot command line or use `fw_setenv` to modify the boot partition.

```plain
u-boot=> setenv mmcdev 3
u-boot=> setenv mmcroot /dev/mmcblk2p4 rootwait rw
u-boot=> save
u-boot=> reset
```

## 4. Issue Log

###### System Time Issue

```plain
root@okmx8mm:~# rauc install /run/media/sda1/update-2025.8.4.raucb -d
Domains: 'rauc'
(rauc:4378): rauc-DEBUG: install started
(rauc:4378): rauc-DEBUG: input bundle: /run/media/sda1/update-2025.8.4.raucb
trying to contact rauc service
rauc-Message: installing /run/media/sda1/update-2025.8.4.raucb: installing
installing `/run/media/sda1/update-2025.8.4.raucb` failed
root@okmx8mm:~# journalctl -u rauc.service -n 100 --no-pager
Jun 20 15:26:40 okmx8mm rauc[3223]: installing /run/media/sda1/update-2025.8.4.raucb: started
Jun 20 15:26:40 okmx8mm rauc[3223]: Mounting bundle '/run/media/sda1/update-2025.8.4.raucb' to '/run/rauc/bundle'
Jun 20 15:26:40 okmx8mm rauc[3223]: installing /run/media/sda1/update-2025.8.4.raucb: Checking and mounting bundle...
Jun 20 15:26:40 okmx8mm rauc[3223]: Reading bundle: /run/media/sda1/update-2025.8.4.raucb
Jun 20 15:26:40 okmx8mm rauc[3223]: Verifying bundle...
Jun 20 15:26:40 okmx8mm rauc[3223]: umount: /run/rauc/bundle: not mounted.
Jun 20 15:26:40 okmx8mm rauc[3223]: Failed mounting bundle: signature verification failed: Verify error:certificate is not yet valid
Jun 20 15:26:40 okmx8mm rauc[3223]: installing /run/media/sda1/update-2025.8.4.raucb: Failed mounting bundle: signature verification failed: Verify error:certificate is not yet valid
Jun 20 15:26:40 okmx8mm rauc[3223]: installing /run/media/sda1/update-2025.8.4.raucb: finished
Jun 20 15:26:40 okmx8mm rauc[3223]: installing `/run/media/sda1/update-2025.8.4.raucb` failed: 1

root@okmx8mm:~# date -s 20250824
root@okmx8mm:~# rauc install /run/media/sda1/update-2025.8.4.raucb -d
Domains: 'rauc'
(rauc:4425): rauc-DEBUG: install started
(rauc:4425): rauc-DEBUG: input bundle: /run/media/sda1/update-2025.8.4.raucb
trying to contact rauc service
rauc-Message: installing /run/media/sda1/update-2025.8.4.raucb: installing
[20155.868460] EXT4-fs (mmcblk2p4): VFS: Can't find ext4 filesystem
[20271.742672] EXT4-fs (mmcblk2p4): mounted filesystem with ordered data mode. Opts: (null)
rauc-Message: installing /run/media/sda1/update-2025.8.4.raucb: idle
installing `/run/media/sda1/update-2025.8.4.raucb` succeeded
```

###### `fw_print` Compilation Error

```plain
forlinx@DESKTOP-JKUAQGE:~/work/ok8mm/OK8MM-linux-sdk/prj/nxp-uboot/uboot-imx$ make envtools
  CHK     include/config/uboot.release
  CHK     include/generated/version_autogenerated.h
  CHK     include/generated/timestamp_autogenerated.h
  UPD     include/generated/timestamp_autogenerated.h
  LD      tools/env/built-in.o
  HOSTCC  tools/env/crc32.o
In file included from tools/env/crc32.c:1:0:
tools/env/../../lib/crc32.c:12:10: fatal error: arpa/inet.h: No such file or directory
 #include <arpa/inet.h>
          ^~~~~~~~~~~~~
compilation terminated.
scripts/Makefile.host:116: recipe for target 'tools/env/crc32.o' failed
make[1]: *** [tools/env/crc32.o] Error 1
Makefile:1504: recipe for target 'envtools' failed
make: *** [envtools] Error 2

forlinx@DESKTOP-JKUAQGE:~/work/ok8mm/OK8MM-linux-sdk/prj/nxp-uboot/uboot-imx$ git diff
diff --git a/Makefile b/Makefile
index 225fa6828cb..923aaf484e9 100644
--- a/Makefile
+++ b/Makefile
@@ -338,7 +338,7 @@ LD          = $(CROSS_COMPILE)ld.bfd
 else
 LD             = $(CROSS_COMPILE)ld
 endif
-CC             = $(CROSS_COMPILE)gcc
+#CC            = $(CROSS_COMPILE)gcc
 CPP            = $(CC) -E
 AR             = $(CROSS_COMPILE)ar
 NM             = $(CROSS_COMPILE)nm

```

###### `env` Configuration File Issue

```plain
Cannot parse config file '/etc/fw_env.config': No such file or directory
Aug 03 00:08:16 okmx8mm rauc[3189]: Error: environment not initialized
Aug 03 00:08:16 okmx8mm rauc[3189]: fw_setenv failed: Child process exited with code 1
Aug 03 00:08:16 okmx8mm rauc[3189]: failed marking as bad
Aug 03 00:08:17 okmx8mm rauc[3189]: Handler error: Failed marking slot rootfs.1 non-bootable
Aug 03 00:08:17 okmx8mm rauc[3189]: installing /run/media/sda1/update-2015.04-1.raucb: Handler error: Failed marking slot rootfs.1 non-bootable
Aug 03 00:08:17 okmx8mm rauc[3189]: installing /run/media/sda1/update-2015.04-1.raucb: finished
Aug 03 00:08:17 okmx8mm rauc[3189]: installing `/run/media/sda1/update-2015.04-1.raucb` failed: 1

```

###### Root Filesystem Cannot Read Correct Environment Variables

The environment variable address is incorrect; add the corresponding configuration in the U-Boot source.

```plain
OK8MM-linux-uboot$ git diff configs/imx8mm_evk_defconfig
diff --git a/configs/imx8mm_evk_defconfig b/configs/imx8mm_evk_defconfig
index b557f55..8f3c92d 100644
--- a/configs/imx8mm_evk_defconfig
+++ b/configs/imx8mm_evk_defconfig
@@ -20,6 +20,10 @@ CONFIG_CMD_FAT=y
 CONFIG_DEFAULT_DEVICE_TREE="fsl-imx8mm-evk"
 CONFIG_DEFAULT_FDT_FILE="ok8mm-evk.dtb"
 CONFIG_ENV_IS_IN_MMC=y
+CONFIG_ENV_SIZE=0x2000
+CONFIG_ENV_OFFSET=0x400000
+CONFIG_SYS_REDUNDAND_ENVIRONMENT
```

## 5. Design Checklist

1. File list

```plain
rootfs：
etc/dbus-1/system.d/rauc.conf
etc/fw_env.config
etc/init.d/Init.sh
etc/rauc/
lib/systemd/system/rauc.service
lib/systemd/system/sysinit.target.wants/rauc.service
usr/bin/fw_printenv
usr/bin/fw_setenv
usr/bin/mksquashfs
usr/bin/rauc
usr/bin/unsquashfs
usr/share/dbus-1/system-services/de.pengutronix.rauc.service

uboot：
Makefile
board/freescale/common/mmc.c
board/freescale/imx8mm_evk/imx8mm_evk.c
configs/imx8mm_evk_defconfig
tools/env/fw_env.c
```

2. Function overview

```plain
root@okmx8mm:~# rauc --help
Usage:
  rauc [OPTION?] <COMMAND>

Options:
  -c, --conf=FILENAME     config file
  --cert=PEMFILE          cert file
  --key=PEMFILE           key file
  --mount=PATH            mount prefix
  --handler-args=ARGS     extra handler arguments
  -d, --debug             enable debug output
  --version               display version
  -h, --help

List of rauc commands:
  bundle        Create a bundle
  checksum      Update a manifest with checksums (and optionally sign it)
  install       Install a bundle
  info          Show file information
  status        Show status

```

References:

RAUC website: [https://rauc.readthedocs.io/en/latest/index.html](https://rauc.readthedocs.io/en/latest/index.html)

Source code: [https://github.com/rauc/rauc](https://github.com/rauc/rauc)

Attachments:

[8mm_rauc_uboot.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2025/patch/45411056/1755247327022-9e93b96f-9918-45ed-8485-8a8a553b3bc2.patch) [8mm_rauc_fs.patch](https://forlinx-book.yuque.com/attachments/yuque/0/2025/patch/45411056/1755247327129-01b11e70-1415-4617-ba1e-62c4bc21beb1.patch)
