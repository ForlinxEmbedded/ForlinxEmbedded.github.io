# OKMX8MP Linux 5.4.70 OTA System Upgrade

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

> **Note:** Verified on the OKMX8MP platform. Other platforms and systems may refer to it and make adjustments as needed.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 13/01/2025 | V1.0 | Initial Version |

## Overview

This document describes how to perform an OTA system upgrade on the OKMX8MP Linux 5.4.70 system.

## 1. Environment Setup

### 1.1 Downloading the Ubuntu 22.04 Build Environment Image

RAUC 1.6 is required, so download the Ubuntu 22.04 ISO image.

Download URL: [https://mirrors.tuna.tsinghua.edu.cn/ubuntu-releases/22.04/](https://mirrors.tuna.tsinghua.edu.cn/ubuntu-releases/22.04/)

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/other/okmx8mp-linux5-4-70-ota-system-upgrade/1719629008657_3ac6bdfc_e757_43b5_bac3_71c0f5b85b64.png)

## 1.2 Changing the GCC Version of the Development Environment

### 1.2.1 Modifying the apt Source

```plain
sudo gedit /etc/apt/sources.list
```

### 1.2.2 Adding a Source at the End of the File

```plain
deb [arch=amd64] http://archive.ubuntu.com/ubuntu focal main universe
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/other/okmx8mp-linux5-4-70-ota-system-upgrade/1719629008839_a09737d7_25a2_469e_b2e8_889298300441.png)

### 1.2.3 Updating the Package Sources

```plain
sudo apt update
```

### 1.2.4 Installing GCC

```plain
sudo apt install gcc-7 g++-7
```

### 1.2.5 Backing Up the Original GCC and G++

```plain
sudo mv /usr/bin/gcc /usr/bin/gcc.bak
sudo mv /usr/bin/g++ /usr/bin/g++.bak
```

### 1.2.6 Linking to gcc-7

```plain
sudo ln -s /usr/bin/gcc-7 /usr/bin/gcc
sudo ln -s /usr/bin/g++-7 /usr/bin/g++
```

### 1.2.7 Testing After Installation

```plain
gcc --version
g++ --version
```

GCC test result:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/other/okmx8mp-linux5-4-70-ota-system-upgrade/1719629009060_4ffb23fc_191b_41e8_9e3c_4353534ee3eb.png)

G++ test result:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/other/okmx8mp-linux5-4-70-ota-system-upgrade/1719629009256_ae09c0ce_3408_4a95_9a1f_96a7c9747774.png)

## 1.3 Installing the RAUC Tool

```plain
sudo apt install rauc
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/other/okmx8mp-linux5-4-70-ota-system-upgrade/1719629009440_14b5a917_772e_497f_9ad2_550de0e87cef.png)

## 2. Source Code Configuration

## 2.1 eMMC Partitioning

Modify `OK8MP-linux-fs/rootfs/etc/init.d/Init.sh` in the source tree.

```plain
#! /bin/sh

## add forlinx user

useradd -k /etc/skel -m -U forlinx -s /bin/bash
passwd forlinx <<EOM
forlinx
forlinx
EOM

DEVICE="/dev/mmcblk2"
#
fdisk $DEVICE <<EOF
n
p
3
13818240
13988608
t
3
c
n
p
4
13988609
30589000

w
EOF

#
partprobe

#
lsblk $DEVICE

resize2fs /dev/mmcblk2p2
/usr/bin/fltest_runRefreshMatrix.sh

## delete Init.sh

sed -i "s/\/etc\/init.d\/Init.sh//g" /etc/rc.local
rm -f /etc/init.d/Init.sh
sync
```

## 2.2 Extracting RAUC and Dependency Tools

(1) Extract `liblz4.tar.bz2` into `/OK8MP-linux-sdk/OK8MP-linux-fs/rootfs/usr/lib`:

```plain
tar -xvf liblz4.tar.bz2
```

(2) Extract `fw_setenv.tar.bz2` into `/OK8MP-linux-sdk/OK8MP-linux-fs/rootfs`:

```plain
tar -xvf  fw_setenv.tar.bz2
```

(3) Extract `unsquashfs.tar.bz2` into `/OK8MP-linux-sdk/OK8MP-linux-fs/rootfs`:

```plain
tar -xvf  unsquashfs.tar.bz2
```

(4) Extract `yocto-rauc-1.5.1.tar.bz2` into `/OK8MP-linux-sdk/OK8MP-linux-fs/rootfs`:

```plain
tar -xvf  yocto-rauc-1.5.1.tar.bz2
```

## 2.3 Modifying Tool Configurations

### 2.3.1 Modifying `fw_env.config` to Specify the env Base Address

`/OK8MP-linux-sdk/OK8MP-linux-fs/rootfs/etc/fw_env.config`

```plain
gedit fw_env.config
```

Delete the original content and add only:

```plain
/dev/mmcblk2 0x400000 0x2000
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/other/okmx8mp-linux5-4-70-ota-system-upgrade/1719629013447_68ff53bf_ecae_48a2_828b_4e5e2a67b162.png)

### 2.3.2 Modifying the RAUC Configuration File

`/OK8MP-linux-sdk/OK8MP-linux-fs/rootfs/etc/rauc/system.conf`

```plain
gedit system.conf
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/other/okmx8mp-linux5-4-70-ota-system-upgrade/1719629013676_cb932902_57c1_4f3a_904a_d31594dae9d1.png)

> **Note: Make sure `compatible` matches the update bundle and the partition contents are correct.**

### 2.3.3 Modifying the Build Script

```plain
forlinx@ubuntu:~/OK8MP-linux-sdk$ gedit tools/fakeroot.fs
```

This part of the script must be commented out:

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/other/okmx8mp-linux5-4-70-ota-system-upgrade/1719629013873_6e3fe35f_d3d4_4d7c_bf35_d080c0fd53e3.png)

### 2.3.4 Modifying the Mount Configuration File

```plain
forlinx@ubuntu:~/OK8MP-linux-sdk/OK8MP-linux-fs/rootfs/etc$ gedit fstab
```

Modify `OK8MP-linux-fs/rootfs/etc/fstab` as follows:

```plain
/dev/mmcblk2p3    /run/media/mmcblk2p3  auto       defaults,sync,noauto  0   0
/dev/mmcblk2p4    /run/media/mmcblk2p4  auto       defaults,sync,noauto  0   0
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/other/okmx8mp-linux5-4-70-ota-system-upgrade/1719629014087_9b4d612f_3a19_442b_8adb_964788144725.png)

> **Note: This prevents automatic partition mounting by services, which would otherwise cause a "partition already mounted" error during upgrade.**

## 3. Generating the Update Bundle

### 3.1 Full Build to Obtain the Required Images

```plain
forlinx@ubuntu:~/OK8MP-linux-sdk$ . /opt/fsl-imx-xwayland/5.4-zeus/environment-set\up-aarch64-poky-linux
forlinx@ubuntu:~/OK8MP-linux-sdk$ . environment-setup-aarch64-poky-linux
forlinx@ubuntu:~/OK8MP-linux-sdk$ ./build.sh all
```

### 3.2 Copying the Images and Key Files

1. Create the `rauc` folder

```plain
forlinx@ubuntu:~$ mkdir rauc
```

2. Create `build` and `bundle` folders under `rauc`

```plain
forlinx@ubuntu:~/rauc$ mkdir build
forlinx@ubuntu:~/rauc$ mkdir bundle
```

3. Copy the built `boot.img` and `rootfs.ext4` from `images` into the `bundle` folder.
4. Extract the provided test key files into the `rauc` folder.

```plain
forlinx@ubuntu:~/rauc$ tar -xvf key.tar.bz2
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/other/okmx8mp-linux5-4-70-ota-system-upgrade/1719629018508_b7a0c939_d6b0_4fd8_bc39_61ec4b29f00b.png)

### 3.3 Creating the Update Bundle Configuration File

Create the `manifest.raucm` update bundle configuration file in the `bundle` folder:

```plain
forlinx@ubuntu:~/rauc/bundle$ gedit manifest.raucm
```

Content:

```plain
[update]
compatible=forlinx-imx8mp
version=r0
description=rauc bundle based on Forlinx-LINUX-5.4.70
build=20240306

[image.rootfs]
filename=rootfs.ext4

[image.boot]
filename=boot.img
```

### 3.4 Building the Update Bundle

1. Create the packaging script

```plain
forlinx@ubuntu:~/rauc$ gedit run.do_bundle.sh
```

Script content:

```plain
#!/bin/sh
if [ -e build/bundle.raucb ]; then
rm build/bundle.raucb
echo "---------------------rm old bundle.raucb-------------------------"
fi
rauc  bundle --debug --cert="development-1.cert.pem" --key="development-1.key.pem"  bundle    build/bundle.raucb
```

2. Grant executable permission to the script

```plain
forlinx@ubuntu:~/rauc$ chmod 777 run.do_bundle.sh
```

3. Generate the update bundle

```plain
forlinx@ubuntu:~/rauc$ ./run.do_bundle.sh
```

        The `bundle.raucb` update bundle is generated in the `build` folder.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/other/okmx8mp-linux5-4-70-ota-system-upgrade/1719629018723_1747a072_d47e_4e11_8a0b_df7817920a07.png)

**Note:** Transfer `bundle.raucb` to the ext4 partition of the development board to avoid permission issues.

## 4. System Upgrade

## 4.1 Checking System Status and Upgrading

```plain
root@OK8MP:~# rauc info bundle.raucb
```

1. Check the archive information

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/other/okmx8mp-linux5-4-70-ota-system-upgrade/1719629024540_060d010b_b3e9_4a09_aa31_51020a2292a4.png)

2. Check the system status

```plain
root@OK8MP:~# rauc status
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/other/okmx8mp-linux5-4-70-ota-system-upgrade/1719629024761_a47144ed_2a19_468a_80bd_0c13afdf3263.png)

3. Upgrade the system

```plain
root@OK8MP:~# rauc install bundle.raucb
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/other/okmx8mp-linux5-4-70-ota-system-upgrade/1719629024956_cacf5c25_6e56_487b_bd06_3126f6758b3b.png)

## 4.2 Switching the Boot Partition

1. Check U-Boot environment variables

```plain
root@OK8MP:~# fw_printenv
```

2. Configure booting from `system_1`

```plain
root@OK8MP:~# fw_setenv doraucboot 1
root@OK8MP:~# sync
root@OK8MP:~# reboot
```

3. Check the system status after rebooting

```plain
root@OK8MP:~# rauc status
```

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/okmx8m-development-manual/other/okmx8mp-linux5-4-70-ota-system-upgrade/1719629025175_2ca28e70_5148_489c_aaea_98048e938983.png)

## 5. Rolling Back the Version

### 5.1 Reconfiguring to Boot from `system_0`

```plain
root@OK8MP:~# fw_setenv doraucboot 0
root@OK8MP:~# fw_printenv
root@OK8MP:~# sync
root@OK8MP:~# reboot
```

RAUC upgrades alternate between two systems. Always pay attention to which partition U-Boot is currently booting from.

## Appendix: Tools and Images

U-Boot image: [uboot.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2025/zip/27181473/1742864054582-89ac9c56-8724-479e-b536-e5786daead6f.zip)

Tool dependencies: [tool-dependencies.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2025/zip/27181473/1742864067921-bd6cfbaa-640b-40d1-8e8b-472a092b6479.zip)

Key files: [key-files.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2025/zip/27181473/1742864077842-3b9369c6-f17d-4467-b703-66af4379a142.zip)

manifest.raucm: [manifest.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2025/zip/27181473/1742864089486-3e1ce696-4886-4d1a-af38-7cf847acce93.zip)

run.do_bundle.sh: [run.do_bundle.sh](https://forlinx-book.yuque.com/attachments/yuque/0/2025/sh/27181473/1742864100639-467f4ab0-0792-4e92-95e8-60af609cca50.sh)
