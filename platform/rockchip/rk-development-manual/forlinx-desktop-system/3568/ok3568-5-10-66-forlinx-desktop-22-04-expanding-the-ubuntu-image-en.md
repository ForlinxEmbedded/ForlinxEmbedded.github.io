# OK3568 5.10.66 Forlinx Desktop 22.04 Expanding the Ubuntu Image

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 31/12/2025 | V1.0 | Initial release |


## Overview

Expand an Ubuntu file system image before mounting it.

## 1. Background

As development progresses, the rootfs image may run out of space. This document describes how to expand an Ubuntu file system image without data loss to install more packages or store more data.

## 2. Procedure

1. Back up the image before expanding:

```text
cp jammy-rootfs.img jammy-rootfs.img.bak
```text
2. If the image is currently mounted, unmount it.

3. Expand the image (this example adds 5 GB):

```text
truncate -s +5G jammy-rootfs.img
```text
4. Check and expand the internal file system:

```text
e2fsck -f jammy-rootfs.img
resize2fs jammy-rootfs.img
```text
5. Remount the image:

```text
sudo mount jammy-rootfs.img ubuntufs/
```text
![Before expansion](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-66-forlinx-desktop-22-04-expanding-the-ubuntu-image-en/1779331578159_6cda2153_94a4_4fae_b3b6_63ce076b54b5.png)

![After expansion](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3568/ok3568-5-10-66-forlinx-desktop-22-04-expanding-the-ubuntu-image-en/1779331596979_a3567370_3fcc_459f_a5fa_4be57c9723ce.png)

Comparing before and after shows that the expansion succeeded. Why is `Avail` 4.7 GB rather than 5.032 GB?

This is due to the ext4 reserved-space mechanism. By default, ext4 reserves 5% of the space for `root` when creating or expanding a file system to prevent the disk from filling completely (which could crash the system) and to reduce fragmentation. Regular users cannot use this reserved space, so it is not counted in `Avail`.

Calculation: 5 GB was added, and 5% (about 250 MB) is reserved by the system, leaving 5 GB − 250 MB = 4.75 GB of additional usable space. Final `Avail`: original 32 MB (about 0.03 GB) + 4.75 GB ≈ 4.78 GB.
