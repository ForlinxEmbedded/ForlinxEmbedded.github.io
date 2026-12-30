# OKT507 eMMC (Linux Application Note)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OKT507-C platforms running Forlinx Desktop 18.04. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 19/07/2022 | V1.0 | Initial Version |
| 01/07/2024 | V1.1 | 1. Corrected the manual content; 2. Added partition descriptions. |

## Overview

This document introduces how to configure eMMC on the OKT507-C development board; users can refer to it for operation.

## I. Method for Adjusting Partition Sizes

### 1. First Locate the Partition Configuration File `sys_partition.fex` at the Following Path:

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-emmc-linux-application-note/1719825319050_2963c74c_9ef2_4f94_a935_045304f46611.png)

### 2. Partition Correspondence

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-emmc-linux-application-note/1719825319301_05460a06_cde9_4cf1_9e91_1651a5282cab.png)

Each `partition` in the `.fex` file corresponds to a system partition, and `UDISK` is the remaining user partition. Adjusting partitions means adjusting the `size` of a partition.

### 3. Modifying the Root Partition Size

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-emmc-linux-application-note/1719825319587_be7904eb_515c_4e57_b857_ceb3200f19e6.png)

1) Parameter description:

`size` is the number of sectors allocated to the partition. The unit of `size` is sectors of 512 bytes.

(Refer to the original manufacturer's document `T507_sys_partition Usage Guide.pdf` for details.)

12582912 sectors correspond to a partition size of: 12582912 * 512 / 1024 / 1024 = 6144 MB (i.e. 6 GB).

- **Note: the partition size in MB corresponding to the sector count cannot be a decimal; when converted from MB to GB, at most one decimal place is allowed**

2) Example: increasing the file system partition by 512 MB

File system partition size: 6144 + 512 = 6656 MB

size : 6656 * 1024 * 1024 / 512 = 13631488

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-emmc-linux-application-note/1719825319830_2f8a4c46_784a_41df_935f_b29a626721bc.png)

The calculation formula is: Y = X * 1024 * 1024 / 512, where X is the desired partition size in MB and Y is the sector count.

### 4. Compiling and Packaging

After modification, compile the source code, package it to generate the image, and flash it to the board using the tool ![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-emmc-linux-application-note/1719825320024_d1398878_fe5e_46e8_9366_9848420ac590.png).

### 5. Final Result

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-emmc-linux-application-note/1719825320309_083b67ac_50d8_40af_8777_0326d121dbea.png)

Run `fdisk -l` to view the disk partition layout.

![](https://assets.forlinx.net/docs_assets/images/platform/allwinner/okt507-c/development-manual/forlinx-desktop-development/okt507-emmc-linux-application-note/1719825320557_7c0fffa9_9597_498d_a92c_18934aabe851.png)
