# OKMX6ULx Linux 4.1.15 Modifying NAND Partition Sizes

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Linux 4.1.15 operating system on the Forlinx OKMX6ULL platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/02/2024 | V1.0 | Initial Version |

## Overview

This document describes how to add a partition to NAND on the OKMX6ULL-S development board. Users can follow this document to perform the operations.

**Note: OKMX6ULL-C has no NAND variant, so this application note applies only to OKMX6ULL-S.**

1. Taking a 256 MB NAND module as an example, modify the device tree file `arch/arm/boot/dts/okmx6ull-s-nand.dts`:

![](https://cdn.nlark.com/yuque/0/2024/png/22794272/1722074175943-6470ead9-587a-40a6-abc7-b102cf5392c8.png)

Note that the first value of `reg` is the start address of the partition, and the second value is the partition length.

The modified partitions must not exceed 256 MB, as the NAND capacity is 256 MB. The partitions listed above total 256 MB.

In the modified partition layout, `nand2` (2 MB) and `nand3` (3 MB) are added, leaving 216 MB for the root file system. Pay attention to the start addresses: the start address of `nand2` is obtained by adding the base address of the root file system partition to its length.

2. After modification, compile and replace the device tree.

3. Test method:

First check the device nodes to verify that seven partition device nodes have been created.

![](https://cdn.nlark.com/yuque/0/2024/png/22794272/1722074196197-8ef7d906-1875-4261-98dd-34e2a4254e61.png)

Create two folders, `nand2` and `nand3`, under `/mnt`:

Then mount the partitions to the `nand2` and `nand3` folders in the root file system.

![](https://cdn.nlark.com/yuque/0/2024/png/22794272/1722074187692-f7841de9-c020-4eab-85b2-3801e0425f78.png)
