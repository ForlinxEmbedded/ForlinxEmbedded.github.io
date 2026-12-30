# OKT153-S Resizing the eMMC Partition (Linux 5.10.198)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document applies to Forlinx ok153 platforms.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

## Overview

This chapter applies to the t153-S eMMC version. Other development boards may refer to it.

## **1. File Path for Modifying Partition Sizes**

Go to `OK153-linux-sdk/device/config/chips/t153/configs/okt153_emmc` and open the file `sys_partition.fex`.

```text
vi /OK153-linux-sdk/device/config/chips/t153/configs/okt153_emmc/sys_partition.fex
```

- Note: for the NAND version, simply replace `okt153_emmc` with `okt153_nand`.

## **2. Checking Partition Sizes**

Take the root directory as an example; here is the code block for the root partition:

```text
[partition]
    name         = rootfs
    size         = 2097152     //1G
    downloadfile = "rootfs.fex"
    user_type    = 0x8000
```

- name="partition name"

- size="partition size"

- downloadfile="file to be flashed into this partition during packaging"

- user_type="system partition"

![](https://cdn.nlark.com/yuque/0/2026/png/59458788/1781745691384-afc9fc67-6a22-4711-bed2-cfe5f7273fdb.png)

The current root partition size is 1 GB, calculated as follows:

- 1 MB = 2048 sectors

- 1 GB = 1024 MB = 2097152 sectors

## 3. Modifying the Partition Size

To change the root partition to 2 GB, use 2 × 2097152 = 4194304.

```text
[partition]
    name         = rootfs
    size         = 4194304     //2G
    downloadfile = "rootfs.fex"
    user_type    = 0x8000
```

After modifying, go to the SDK directory and run `./build.sh` to build, `./build.sh pack` to package, and flash the image.

![](https://cdn.nlark.com/yuque/0/2026/png/59458788/1781746576616-5be3deca-1c28-43af-b9e6-62b3fdb6a76d.png)

You can see that the root partition is now 2 GB.

## 4. Additional Information

Partitions specified by name in the file:

- `boot-resource`: boot resources

- `env`: U-Boot environment variables

- `env-redund`: backup of U-Boot environment variables

- `amp-freertos`: ARM coprocessor firmware

- `riscv0`: RISC-V coprocessor firmware

- `private`: private data

- `boot`: Linux kernel

- `rootfs`: root file system

- `UDISK`: user data storage
