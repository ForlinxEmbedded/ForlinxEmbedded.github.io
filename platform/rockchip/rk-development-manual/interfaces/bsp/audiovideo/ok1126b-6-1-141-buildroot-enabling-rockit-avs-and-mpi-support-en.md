# OK1126B 6.1.141 Buildroot Enabling rockit, avs, and mpi Support

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 06/08/2026 | V1.0 | Initial release |

## Overview

This article mainly describes how to enable rockit, avs, and mpi support on OK1126B. It applies to OK1126B Linux6.1.141 R1 materials; other platforms can use it as a reference, but differences exist between platforms and customers need to adapt it to their own use.

# 1. Building the Source Code
Note: before applying the patches, build the source code once according to the manual.

Build manual link: [https://forlinx-book.yuque.com/rh74yu/ok1126b/fb99f67586559c43dead6f45bc68dba2](https://forlinx-book.yuque.com/rh74yu/ok1126b/fb99f67586559c43dead6f45bc68dba2)

You must delete rootfs.ext4 and then rebuild the file system separately; otherwise the file system changes in the patches below will not take effect.

# 2. Applying the Patches
## 2.1 source Patches
Find patch.zip in the attachment, extract it, copy all patches into the OK1126B-linux-source directory, and apply them one by one.

```shell
cd OK1126B-linux-source
patch -p1 < 0001-OK1126B-31330-rockit-rockit-kmpp-rockit.patch
```

If an error similar to the following occurs when applying a patch, handle it as follows:

![Image](https://cdn.nlark.com/yuque/0/2026/png/22794272/1786003103708-b46a02a4-3d74-43e1-8757-0e349c7d9f42.png)

The error indicates that applying the patch to buildroot/configs/rockchip_ok1126b-s_defconfig failed; check the generated .rej file.

```shell
cat buildroot/configs/rockchip_ok1126b-s_defconfig.rej
```

![Image](https://cdn.nlark.com/yuque/0/2026/png/22794272/1786003119940-737108d3-308c-463f-91a4-c80616351859.png)

You can see that adding the BR2_PACKAGE_ROCKIT=y option failed, so we can manually edit buildroot/configs/rockchip_ok1126b-s_defconfig.

```shell
vi buildroot/configs/rockchip_ok1126b-s_defconfig
```

Search for the BR2_PACKAGE_PHP_EXT_TOKENIZER option shown above and add BR2_PACKAGE_ROCKIT=y below it.

![Image](assets/image-20260805154022-nmwlmj2.png)![Image](https://cdn.nlark.com/yuque/0/2026/png/22794272/1786003137660-05e99d19-bb6e-428d-9fb3-6334e86e0682.png)

## 2.2 kernel Patches
```shell
cd kernel/
patch -p1 < ../0001-32317-enable-avsp-and-fec.patch
```

## 2.3 external Patches
```shell
cd external/
patch -p1 < ../0001-OK1126B-31330-ipc_drv_ko-ipc_drv_ko.patch
patch -p1 < ../0002-OK1126B-31330-ipc_drv_ko-version.h.patch
patch -p1 < ../0001-32317-use-newer-avs-lib.patch 
```

Note: 0001-32317-use-newer-avs-lib.patch contains binary files, so errors when applying the patch are normal. After running the commands above, manually copy the avs folder from the attachment to replace the avs folder under external.

# 3. Building
Run ./build.sh to perform a full build.

```shell
./build.sh
```

# 4. Verification
Run find to search for the corresponding names; you will see that the relevant files have been generated.

```shell
find -name rockit*
```

![Image](assets/image-20260805174147-41v6ebe.png)![Image](https://cdn.nlark.com/yuque/0/2026/png/22794272/1786003151227-52552b65-023a-4678-a815-64ad6a613f59.png)

5. ANNEX
[avs.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/22794272/1786009402310-2062d3a0-ac14-46a1-bbed-0951c1fa0878.zip)[patch.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2026/zip/22794272/1786003225641-5d05f028-74e5-4139-b36a-aec0ea51b3d2.zip)
