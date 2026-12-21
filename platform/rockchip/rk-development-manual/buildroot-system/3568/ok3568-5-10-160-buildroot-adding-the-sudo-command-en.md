# OK3568 5.10.160 Buildroot Adding the sudo Command

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 24/09/2024 | V1.0 | Initial release |

## 1. Overview
This document describes how to enable the `sudo` option in the graphical configuration interface.

## 2. Modification Method
Open the graphical configuration interface and modify the filesystem configuration:

```text
forlinx@ubuntu22:~/3568.5.10/OK3568_Linux_fs$ cd buildroot/
forlinx@ubuntu22:~/3568.5.10/OK3568_Linux_fs/buildroot$ make menuconfig
```

![menuconfig](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-adding-the-sudo-command-en/1726622913543_535b6605_68e7_4e5d_b05b_83ca274d8f17.png)

Select the `sudo` option, then save and exit.

![Save and exit](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-adding-the-sudo-command-en/1726622928403_0253b097_df45_43df_8bdf_a63a8fa2a01b.png)

```text
forlinx@ubuntu22:~/3568.5.10/OK3568_Linux_fs/buildroot$ cp configs/OK3568_defconfig configs/OK3568_defconfig.bak      # back up the filesystem configuration
forlinx@ubuntu22:~/3568.5.10/OK3568_Linux_fs/buildroot$ cp output/OK3568/.config configs/OK3568_defconfig           # apply the graphical configuration
forlinx@ubuntu22:~/3568.5.10/OK3568_Linux_fs$ ./build.sh buildroot                                                  # rebuild the filesystem separately
forlinx@ubuntu22:~/3568.5.10/OK3568_Linux_fs$ ./build.sh                                                            # generate the complete system image
```

You can flash `rootfs.img` alone, or flash the complete `update.img` firmware:

```text
forlinx@ubuntu22:~/3568.5.10/OK3568_Linux_fs$ ls rockdev
recovery.img  rootfs.img  uboot.img  update.img  userdata.img  MiniLoaderAll.bin  boot.img  misc.img  oem.img  parameter.txt
```

The result after enabling `sudo` is shown below:

![sudo enabled](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/ok3568-5-10-160-buildroot-adding-the-sudo-command-en/1726626881780_ba32cf73_921e_4b62_8a1d_4a88e20e0a67.png)
