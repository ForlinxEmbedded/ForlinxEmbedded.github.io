# OK3568 5.10.160 Buildroot Installing device-mapper (dmsetup)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/09/2024 | V1.0 | Initial release |

## 1. Overview
By configuring the kernel and the filesystem, the `dmsetup` command can be made available on the development board.

## 2. Modification Method

### 2.1 Modifying the Configuration Files
Add device-mapper support to the kernel. It is strongly recommended to edit `defconfig` directly; using the graphical configuration interface may cause errors.

```text
forlinx@ubuntu22:~/3568.5.10/OK3568_Linux_fs$ vi kernel/arch/arm64/configs/OK3568-C-linux_defconfig
```

Add the following lines:

```text
CONFIG_BLK_DEV_DM_BUILTIN=y
CONFIG_BLK_DEV_DM=y
CONFIG_DM_USER=y
```

![Added kernel options](https://cdn.nlark.com/yuque/0/2024/png/46863139/1726802531909-a180c4e2-54b4-46e4-9701-6cbc6d658c66.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_16%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp)

Add device-mapper support to Buildroot:

```text
forlinx@ubuntu22:~/3568.5.10/OK3568_Linux_fs/buildroot$ make menuconfig
```

![Buildroot device-mapper option](https://cdn.nlark.com/yuque/0/2024/png/46863139/1726212075724-40abfd9a-50ee-43c5-9e73-844b7f33e221.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_32%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp)

Select **Save** and exit.

![Save configuration](https://cdn.nlark.com/yuque/0/2024/png/46863139/1726212232672-1d60b483-81d1-4e3c-9c77-7dc6c0ddb4b9.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_32%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp)

Save the modified configuration file. Before running the following command, make sure that the Buildroot configuration file `OK3568_defconfig` has been backed up.

```text
forlinx@ubuntu22:~/3568.5.10/OK3568_Linux_fs/buildroot$ cp output/OK3568/.config configs/OK3568_defconfig
```

### 2.2 Building
```text
forlinx@ubuntu22:~/3568.5.10/OK3568_Linux_fs$ ./build.sh buildroot   # build the filesystem separately
Log saved at /home/forlinx/3568.5.10/OK3568_Linux_fs/output/sessions/2024-09-13_15-25-41

Using rootfs system(buildroot) from cmdline

==========================================
          Final configs
==========================================
RK_BOOT_FIT_ITS=boot.its
......
......        # output omitted
......
Preparing extra partitions...
Running 99-owner.sh for /home/forlinx/3568.5.10/OK3568_Linux_fs/buildroot/output/OK3568/target (buildroot init=busybox)...
Running 30-rootfs.sh - build_buildroot /home/forlinx/3568.5.10/OK3568_Linux_fs/output/rootfs succeeded.
Running 30-rootfs.sh - build_rootfs buildroot succeeded.
forlinx@ubuntu22:~/3568.5.10/OK3568_Linux_fs$ ./build.sh   # full build
Log saved at /home/forlinx/3568.5.10/OK3568_Linux_fs/output/sessions/2024-09-13_15-32-55

==========================================
          Final configs
==========================================
RK_BOOT_FIT_ITS=boot.its
RK_BOOT_IMG=boot.img
RK_BUILDROOT_CFG=OK3568
......
......        # output omitted
......
Saving kernel files...
Saving images...
Saving build info...
Saving build logs...
Running 99-all.sh - build_save succeeded.
Running 99-all.sh - build_allsave succeeded.
forlinx@ubuntu22:~/3568.5.10/OK3568_Linux_fs$ ls rockdev
MiniLoaderAll.bin  boot.img  update.img  misc.img  oem.img  parameter.txt  recovery.img  rootfs.img  uboot.img  userdata.img
```

## 3. Verification
Check the installed version on the board:

```text
root@OK3568-buildroot:~# dmsetup --version
```

![dmsetup version](https://cdn.nlark.com/yuque/0/2024/png/46863139/1726212725367-e0838b3a-5053-45b2-91d1-b5f08e8f3c97.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_16%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp)
