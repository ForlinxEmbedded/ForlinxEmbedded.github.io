# OK3562 5.10.198 Buildroot Adding User Files and Applications to the Image

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 07/01/2025 | V1.0 | Initial release |

## 1. Introduction

This document describes how to place files, programs, applications, and libraries required by a user product into the source tree so that they are compiled into the image. This avoids having to copy programs to the development board separately after flashing.

## 2. Modification Method

### 2.1 Method 1: Add Files Directly to the Source Tree

**Placement paths:**

- User programs: `/OK3562-linux-source/buildroot/board/forlinx/ok3562/fs-overlay/usr/bin`
- Configuration files: `/OK3562-linux-source/buildroot/board/forlinx/ok3562/fs-overlay/etc`
- Library files: `/OK3562-linux-source/buildroot/board/forlinx/ok3562/fs-overlay/lib`

You can also create your own directories under `/OK3562-linux-source/buildroot/board/forlinx/ok3562/fs-overlay/` to store your files. This document uses the `aarch64-buildroot-linux-gnu_sdk-buildroot.tar.gz` archive as an example.

**Note added on 02/07/2026 (OK3506 example, unrelated to this manual but provided for reference):** on OK3506, add your auto-start entry to `/OK3506_Linux_Source/device/rockchip/common/extra-parts/userdata/normal/autorun.sh` in the boot auto-start script.

#### Copy the File to the Target Path

Create a directory named `test` under `/OK3562-linux-source/buildroot/board/forlinx/ok3562/fs-overlay/` and place the `aarch64-buildroot-linux-gnu_sdk-buildroot.tar.gz` archive in it:

![Archive placed in the fs-overlay test directory](https://cdn.nlark.com/yuque/0/2025/png/45201767/1736226731568-b5915eee-bff5-42f8-a9c2-c2a7cc9b7094.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_17%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp)

#### Build the Source

Run the full build command `./build.sh all`. After the build, the `test` directory containing the archive appears in `OK3562-linux-fs/rootfs`:

![Generated test directory in rootfs](https://cdn.nlark.com/yuque/0/2025/png/45201767/1736226786955-fc35aff3-10fa-48cf-a4f2-d7e4b0ad174a.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_16%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp)

#### Verify on the Development Board

Flash the generated `update.img` and boot the board. The `test` directory exists in the filesystem:

![test directory on the development board](https://cdn.nlark.com/yuque/0/2025/png/45201767/1736226826402-413e4697-caf8-468f-b3e7-d6499af3a7e8.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_36%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp)

The test is successful. This method is permanent: it only needs to be performed once. Afterwards, modifying the device tree or driver configuration in the source and rebuilding the image still includes the added files.

#### Remove the Added Files

When removing the files, delete not only those added under `OK3562-linux-source/buildroot/board/forlinx/ok3562/fs-overlay/` but also check `OK3562-linux-source/buildroot/output`. For example, the build above also created `test/aarch64-buildroot-linux-gnu_sdk-buildroot.tar.gz` under `OK3562-linux-source/buildroot/output/OK3562_Linux/target/`; this copy must be deleted manually as well. Rebuild after deletion.

### 2.2 Method 2: Mount rootfs.ext2

If the source has already been built, or the files are only needed in a single image, use the `rootfs.ext2` mounting method.

**rootfs.ext2 path: `OK3562-linux-source/buildroot/output/OK3562_Linux/images`**

#### Mount rootfs.ext2 and Copy the File In

```text
forlinx@ubuntu:~/work/OK3562-linux-source$ cd buildroot/output/OK3562_Linux/images
forlinx@ubuntu:~/work/OK3562-linux-source/buildroot/output/OK3562_Linux/images$ ls
rootfs.cpio  rootfs.cpio.gz  rootfs.ext2  rootfs.ext4  rootfs.squashfs  rootfs.tar
forlinx@ubuntu:~/work/OK3562-linux-source/buildroot/output/OK3562_Linux/images$ mkdir rootfs
forlinx@ubuntu:~/work/OK3562-linux-source/buildroot/output/OK3562_Linux/images$ sudo mount rootfs.ext2 rootfs
[sudo] password for forlinx:
forlinx@ubuntu:~/work/OK3562-linux-source/buildroot/output/OK3562_Linux/images$ cd rootfs/
forlinx@ubuntu:~/work/OK3562-linux-source/buildroot/output/OK3562_Linux/images/rootfs$ ls
bin  busybox.fragment  dev  etc  home  info  lib  lib64  linuxrc  lost+found  media  mnt  oem  opt  proc  root  run  sbin  sys  test  tmp  userdata  usr  var
forlinx@ubuntu:~/work/OK3562-linux-source/buildroot/output/OK3562_Linux/images/rootfs$ sudo cp /mnt/hgfs/share/aarch64-buildroot-linux-gnu_sdk-buildroot.tar.gz ./
forlinx@ubuntu:~/work/OK3562-linux-source/buildroot/output/OK3562_Linux/images/rootfs$ cd ..
forlinx@ubuntu:~/work/OK3562-linux-source/buildroot/output/OK3562_Linux/images$ sudo umount rootfs
```

The file is now placed directly in the compiled image.

⚠️ **Note:** By default `rootfs.ext2` is 1.7 GB. If the file copied in is too large, the following error occurs: `cp: Error writing './aarch64-buildroot-linux-gnu_sdk-buildroot.tar.gz' : No space on device`. In that case, enlarge `rootfs.ext2` with the commands below before copying. Make sure `rootfs.ext2` is unmounted first.

```text
forlinx@ubuntu:~/work/OK3562-linux-source/buildroot/output/OK3562_Linux/images$ dd if=/dev/zero bs=1M count=0 seek=2000 of=rootfs.ext2		// This command writes no data to rootfs.ext2; it only extends the file size to 2 GB
0+0 records in
0+0 records out
0 bytes copied, 0.000348683 s, 0.0 kB/s
forlinx@ubuntu:~/work/OK3562-linux-source/buildroot/output/OK3562_Linux/images$ e2fsck -f rootfs.ext2
e2fsck 1.46.5 (30-Dec-2021)
Pass 1: Checking inodes, blocks, and sizes
Pass 2: Checking directory structure
Pass 3: Checking directory connectivity
Pass 4: Checking reference counts
Pass 5: Checking group summary information
rootfs: 9137/70128 files (0.1% non-contiguous), 249143/280320 blocks
forlinx@ubuntu:~/work/OK3562-linux-source/buildroot/output/OK3562_Linux/images$ resize2fs rootfs.ext2
resize2fs 1.46.5 (30-Dec-2021)
Resizing the filesystem on rootfs.ext2 to 512000 (4k) blocks.
The filesystem on rootfs.ext2 is now 512000 (4k) blocks.

forlinx@ubuntu:~/work/OK3562-linux-source/buildroot/output/OK3562_Linux/images$ ls -lh
total 3.5G
drwxrwxr-x 2 forlinx forlinx 4.0K Jan  7 09:30 rootfs
-rw-r--r-- 1 forlinx forlinx 906M Jan  7 11:13 rootfs.cpio
-rw-r--r-- 1 forlinx forlinx 385M Jan  7 11:15 rootfs.cpio.gz
-rw-r--r-- 1 forlinx forlinx 2.0G Jan  7 11:21 rootfs.ext2
lrwxrwxrwx 1 forlinx forlinx   11 Jan  7 11:15 rootfs.ext4 -> rootfs.ext2
drwxrwxr-x 2 forlinx forlinx 4.0K Jan  7 10:02 rootfs_old
-rw-r--r-- 1 forlinx forlinx 383M Jan  7 11:15 rootfs.squashfs
-rw-r--r-- 1 forlinx forlinx 920M Jan  7 11:16 rootfs.tar
forlinx@ubuntu:~/work/OK3562-linux-source/buildroot/output/OK3562_Linux/images$ sudo mount rootfs.ext2 rootfs
forlinx@ubuntu:~/work/OK3562-linux-source/buildroot/output/OK3562_Linux/images$ cd rootfs/
forlinx@ubuntu:~/work/OK3562-linux-source/buildroot/output/OK3562_Linux/images/rootfs$ sudo cp /mnt/hgfs/share/aarch64-buildroot-linux-gnu_sdk-buildroot.tar.gz ./
forlinx@ubuntu:~/work/OK3562-linux-source/buildroot/output/OK3562_Linux/images/rootfs$ cd ..
forlinx@ubuntu:~/work/OK3562-linux-source/buildroot/output/OK3562_Linux/images$ sudo umount rootfs
```

#### Update the Image

```text
forlinx@ubuntu:~/work/OK3562-linux-source/buildroot/output/OK3562_Linux/images$ cd ../../../../../
forlinx@ubuntu:~/work/OK3562-linux-source$ ./build.sh updateimg
```

#### Verify on the Development Board

![File present on the development board](https://cdn.nlark.com/yuque/0/2025/png/45201767/1736227594069-4929ea4c-8166-4b0e-82da-90c0787a1ab7.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_27%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp)

The test is successful. This method applies to the current image only: if the source is rebuilt later, the change is lost and must be applied again.
