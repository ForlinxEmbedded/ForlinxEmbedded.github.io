# OK3568 5.10.160 Buildroot Packaging Applications or Data into an Image

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 08/02/2025 | V1.0 | Initial release |

## 1. Overview
The rootfs image of a Buildroot system is essentially the directory tree before packaging, converted into an ext4 image. To include applications, libraries, configuration files, data, or scripts in the image, place those files in the directory tree before packaging. This document describes three methods; choose the one that fits your scenario.

## 2. Method 1: Using the rootfs Overlay
Use the rootfs overlay to place precompiled programs, data, and scripts.

Place the precompiled application `myapp` and its libraries in the overlay directory:

![Overlay directory](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-packaging-applications-or-data-into-an-image-en/1795139511287_9090c1b2_70b1_415f_95e7_7b75c4cf864b.png)

Configuration files can be placed under `/etc/` on the board. Create the corresponding path in the overlay directory:

```text
mkdir -p etc/myapp
cp myapp.conf etc/myapp/myapp.conf
```

Scripts can be placed under `/usr/bin/` on the board. Set the permissions:

```text
chmod 755 usr/bin/myscript.sh
```

Set the permissions for the application:

```text
chmod 755 usr/bin/myapp
```

> Notes:
>
> 1. Store data files in the `userdata` partition on the board. The root partition is mounted read-only by default; do not store data that needs to be modified at runtime under the root partition.
> 2. For R6 and later material versions, remove the prebuilt `rootfs.ext4` under `source/prebuilts/forlinx/OK3568/buildroot/` first; otherwise, the filesystem will not actually be rebuilt.

After making the changes, run `./build.sh` for a full build or `./build.sh buildroot` to build the filesystem separately, then flash the image to the board. The programs and scripts will appear in the corresponding directories.

## 3. Method 2: Modifying the target Directory
Add files directly to the `target` directory, which is the root directory tree before packaging, and then repackage the image. This method is suitable for quick temporary verification.

The `target` directory is located at:

```text
buildroot/output/OK3568/target/
```

![target directory](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-packaging-applications-or-data-into-an-image-en/1795140843864_646d33f6_ddfb_4ec0_a2de_5cd354ec39b7.png)

Copy the application to the location corresponding to `/usr/bin/` on the board, or add it in another directory. Then return to the root directory and run the packaging command or a full build:

```text
./build.sh buildroot
```

The generated image is located at `buildroot/output/OK3568/images/rootfs.ext2`.

> Notes:
>
> 1. Files in the `target` directory are packaged into the image. After building, check this directory to confirm that the files are in place.
> 2. This is a temporary change. Rebuilding a package or running `clean` will recreate the `target` directory and the added files will be lost. Use the overlay method for production firmware.
> 3. Do not delete existing system files from `target`; doing so may prevent the system from starting.

## 4. Method 3: Mounting the Filesystem Image
Mount the rootfs image in a directory on Ubuntu, modify the files directly, unmount the image, and then flash it. This method is suitable for small changes to a factory image without rebuilding the filesystem.

The rootfs image is a pure ext4 filesystem located at `buildroot/output/OK3568/images/rootfs.ext2`. It is recommended to copy it to a working directory and make a backup first.

Mount the image:

```text
mkdir -p /mnt/rootfs
sudo mount -o loop rootfs.ext2 /mnt/rootfs
```

![Mounted image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-packaging-applications-or-data-into-an-image-en/1795141497949_7cb832df_398a_4b4b_af94_8e2130f6aa9c.png)

Grant modification permissions:

```text
sudo chown forlinx:forlinx rootfs -R
```

![Permission granted](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-packaging-applications-or-data-into-an-image-en/1795141644740_7992f996_9e4b_4689_b36a_39c81cba6cf5.png)

You can now add programs or scripts as described in Method 2. When finished, unmount the image:

```text
sudo umount /mnt/rootfs
```

You can then flash `rootfs.ext2` directly. To flash a complete image, package it first:

```text
./build.sh updateimg
```

Then flash `update.img`.
