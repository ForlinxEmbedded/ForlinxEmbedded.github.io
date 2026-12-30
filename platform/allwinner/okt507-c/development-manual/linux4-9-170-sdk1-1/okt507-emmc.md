# OKT507 eMMC Usage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKT507-C platforms running Linux 4.9.170. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 19/07/2022 | V1.0 | Initial Version |
| 01/07/2024 | V1.1 | 1. Corrected the manual content; 2. Added partition descriptions. |

## Overview

This document introduces how to configure eMMC on the OKT507-C development board; users can refer to it for operation.

## I. Method for Adjusting Partition Sizes

### 1. First Locate the Partition Configuration File `sys_partition.fex` at the Following Path:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-emmc/1719812700346_51b91fad_b395_419b_88ef_ec259dd62e0a.png)

### 2. Partition Correspondence

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-emmc/1719812700599_814005d0_ee32_4236_acdb_758a3dd78483.png)

Each `partition` in the `.fex` file corresponds to a system partition, and `UDISK` is the remaining user partition. Adjusting partitions means adjusting the `size` of a partition.

### 3. Modifying the Root Partition Size

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-emmc/1719812701026_67783629_2f91_440d_b7cb_3654ca5d4eb8.png)

1) Parameter description:

`size` is the number of sectors allocated to the partition. The unit of `size` is sectors of 512 bytes.

(Refer to the original manufacturer's document `T507_sys_partition Usage Guide.pdf` for details.)

4194304 sectors correspond to a partition size of: 4194304 * 512 / 1024 / 1024 = 2048 MB (i.e. 2 GB).

- **Note: the partition size in MB corresponding to the sector count cannot be a decimal; when converted from MB to GB, at most one decimal place is allowed**

2) Example: increasing the file system partition by 512 MB

File system partition size: 2048 + 512 = 2560 MB

size : 2560 * 1024 * 1024 / 512 = 5242880

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-emmc/1719812701264_b68c9fd7_296d_4e00_9f64_9819c4265c3a.png)

The calculation formula is: Y = X * 1024 * 1024 / 512, where X is the desired partition size in MB and Y is the sector count.

### 4. Compiling and Packaging

After modification, compile the source code, package it to generate the image, and flash it to the board using the tool ![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-emmc/1719812701474_37a48607_cbfd_4ff0_baed_bab5f395fb66.png).

### 5. Final Result

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-emmc/1719812701683_caa3e4e9_db63_467a_9af8_9af9c90bb2a2.png)

Run `fdisk -l` to view the disk partition layout.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/linux4-9-170-sdk1-1/okt507-emmc/1719812701907_c64ecea7_7b46_44aa_995c_dc669c58f9a6.png)
