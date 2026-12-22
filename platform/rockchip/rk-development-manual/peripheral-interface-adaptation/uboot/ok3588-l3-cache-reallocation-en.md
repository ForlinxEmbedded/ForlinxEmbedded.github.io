# OK3588 L3 Cache Reallocation

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 28/11/2025 | V1.0 | Initial release |

## Overview

This document briefly describes how to reallocate the L3 Cache. It applies to OK3588 and other Rockchip models.

## I. L3 Cache Description

The ARM Cortex-A55/Cortex-A76 architecture supports partitioning the L3 space. The L3 memory space is divided into 4 blocks, and each CPU can be configured to use which of these 4 blocks. This can be configured in `RKBOOT/RKXXXXMINIALL.ini` in `rkbin` (where `RKXXXX` is the chip number), as shown below:

```ini
[BOOT1_PARAM]
WORD_3=0xcc33
```

| L3 Space / CPU | cpu3 | cpu2 | cpu1 | cpu0 |
| :---: | :---: | :---: | :---: | :---: |
| bit0 (P0) |  |  | √ | √ |
| bit1  (P1) |  |  | √ | √ |
| bit2 (P2) | √ | √ |  |  |
| bit3 (P3) | √ | √ |  |  |

The value `0xcc33` for `WORD_3` means (with P0, P1, P2, P3 denoting the 4 blocks of L3 space):

+ cpu0 and cpu1 share L3 blocks P0 and P1.
+ cpu2 and cpu3 share L3 blocks P2 and P3.

Detailed description of the `WORD_3` configuration value (32 bits in total; each CPU occupies 4 bits, corresponding in order to L3 cache blocks P0~P3. A bit set to 1 means that L3 partition is allocated to that CPU, and 0 means it is not allocated):

+ bit0~bit3: mask bits for the 4 L3 blocks allocated to cpu0; bit0=1 means the first L3 block is allocated to cpu0, bit1=1 means the second block is allocated to cpu0, and so on.
+ bit4~bit7: mask bits for the 4 L3 blocks allocated to cpu1.
+ bit8~bit11: mask bits for the 4 L3 blocks allocated to cpu2.
+ bit12~bit15: mask bits for the 4 L3 blocks allocated to cpu3.
+ bit16~bit19: mask bits for the 4 L3 blocks allocated to cpu4.
+ bit20~bit23: mask bits for the 4 L3 blocks allocated to cpu5.
+ bit24~bit27: mask bits for the 4 L3 blocks allocated to cpu6.
+ bit28~bit31: mask bits for the 4 L3 blocks allocated to cpu7.

After configuration, you can confirm it from the following boot log:

```text
INFO:    L3 cache partition cfg-cc33
```

**Note**

+ Without the above configuration, the L3 cache partition feature is not enabled and all CPUs share the L3 cache.
+ If an L3 partition is not allocated to any CPU, that partition is shared by all CPUs.
+ If a CPU is not allocated any L3 partition and there is no shared L3 partition, then L3 block P0 is assigned to that CPU.

## II. Usage Example

For example: cpu7 exclusively uses P3, while the other cores share the remaining 3 blocks (P0, P1, P2).

| L3 Space / CPU | cpu7 | cpu6 | cpu5 | cpu4 | cpu3 | cpu2 | cpu1 | cpu0 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| bit0 (P0) |  | √ | √ | √ | √ | √ | √ | √ |
| bit1  (P1) |  | √ | √ | √ | √ | √ | √ | √ |
| bit2 (P2) |  | √ | √ | √ | √ | √ | √ | √ |
| bit3 (P3) | √ |  |  |  |  |  |  |  |

So it can be configured as: `1000 0111 0111 0111 0111 0111 0111 0111`.

That is, modify `RKBOOT/RKXXXXMINIALL.ini` as follows:

```ini
[BOOT1_PARAM]
WORD_3=0x87777777
```
