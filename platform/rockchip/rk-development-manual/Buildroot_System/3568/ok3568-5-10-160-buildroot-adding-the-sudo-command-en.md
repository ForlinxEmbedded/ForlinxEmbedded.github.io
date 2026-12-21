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

![menuconfig](https://cdn.nlark.com/yuque/0/2024/png/46863139/1726622913543-535b6605-68e7-4e5d-b05b-83ca274d8f17.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_32%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp)

Select the `sudo` option, then save and exit.

![Save and exit](https://cdn.nlark.com/yuque/0/2024/png/46863139/1726622928403-0253b097-df45-43df-8bdf-a63a8fa2a01b.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_32%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp)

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

![sudo enabled](https://cdn.nlark.com/yuque/0/2024/png/46863139/1726626881780-ba32cf73-921e-4b62-8a1d-4a88e20e0a67.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_30%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp)
