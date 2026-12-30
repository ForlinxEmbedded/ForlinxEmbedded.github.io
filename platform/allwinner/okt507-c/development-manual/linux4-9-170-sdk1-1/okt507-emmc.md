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

## 1. First Locate the Partition Configuration File `sys_partition.fex` at the Following Path:

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719812700346-51b91fad-b395-419b-88ef-ec259dd62e0a.png)

## 2. Partition Correspondence

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719812700599-814005d0-ee32-4236-acdb-758a3dd78483.png)

Each `partition` in the `.fex` file corresponds to a system partition, and `UDISK` is the remaining user partition. Adjusting partitions means adjusting the `size` of a partition.

## 3. Modifying the Root Partition Size

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719812701026-67783629-2f91-440d-b7cb-3654ca5d4eb8.png)

1) Parameter description:

`size` is the number of sectors allocated to the partition. The unit of `size` is sectors of 512 bytes.

(Refer to the original manufacturer's document `T507_sys_partition Usage Guide.pdf` for details.)

4194304 sectors correspond to a partition size of: 4194304 * 512 / 1024 / 1024 = 2048 MB (i.e. 2 GB).

- **Note: the partition size in MB corresponding to the sector count cannot be a decimal; when converted from MB to GB, at most one decimal place is allowed**

2) Example: increasing the file system partition by 512 MB

File system partition size: 2048 + 512 = 2560 MB

size : 2560 * 1024 * 1024 / 512 = 5242880

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719812701264-b68c9fd7-296d-4e00-9f64-9819c4265c3a.png)

The calculation formula is: Y = X * 1024 * 1024 / 512, where X is the desired partition size in MB and Y is the sector count.

## 4. Compiling and Packaging

After modification, compile the source code, package it to generate the image, and flash it to the board using the tool ![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719812701474-37a48607-cbfd-4ff0-baed-bab5f395fb66.png).

## 5. Final Result

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719812701683-caa3e4e9-db63-467a-9af8-9af9c90bb2a2.png)

Run `fdisk -l` to view the disk partition layout.

![](https://cdn.nlark.com/yuque/0/2024/png/22851183/1719812701907-c64ecea7-7b46-44aa-995c-dc669c58f9a6.png)
