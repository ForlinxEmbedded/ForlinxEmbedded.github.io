# OK62xx-C eMMC Usage Precautions

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document applies to Forlinx ti_ti_online platforms.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 07/05/2025 | V1.0 | Initial Version |

## Overview

Basic eMMC information and optimization measures for eMMC failures caused by frequent data writes in applications.

### eMMC Basic Information

In some embedded system development scenarios, applications need to read and write data. Frequent read/write operations may cause problems such as failure to boot or data loss on the storage medium. This document introduces the physical characteristics of storage media, erase/write mechanisms, the eMMC health monitoring tool provided by Forlinx, and application-level optimization measures.

The mainstream storage media used in embedded scenarios are eMMC and NAND. The difference is that an eMMC integrates NAND Flash and a NAND Flash controller in one package. The controller mainly handles bad block management, ECC verification, wear leveling, data retention, address management and mapping, etc. The physical characteristics and erase/write mechanism of eMMC itself cause its lifespan to be exhausted under frequent read/write operations.

### Physical Limitations

eMMC lifespan is generally defined by the total number of erase/write cycles across all storage blocks. Since eMMC includes internal wear leveling, its lifespan usually refers to the total number of program/erase cycles all blocks can endure. eMMC wear-out is mainly caused by physical limitations: the NAND Flash cells inside have a limited number of program/erase cycles. NAND Flash endurance refers to the number of times a memory cell can be written. Different NAND Flash types such as SLC, MLC, TLC, and QLC differ in endurance and performance. Typically TLC and QLC have fewer P/E cycles, while SLC has more but is more expensive. For example, MLC endurance is usually 3,000–5,000 cycles, while TLC is about 1,000–3,000 cycles. In embedded applications, low-capacity devices usually use SLC or MLC, and high-capacity devices usually use TLC.

- **SLC** (Single-Level Cell): fast, long lifespan, expensive, with a theoretical endurance of about 100,000 P/E cycles.

- **MLC** (Multi-Level Cell): relatively fast, relatively long lifespan, relatively expensive, with a theoretical endurance of 3,000–5,000 P/E cycles.

- **TLC** (Trinary-Level Cell): relatively slow, shorter lifespan, lowest cost, with a theoretical endurance of 1,000–3,000 P/E cycles.

- **QLC** (Quad-Level Cell): larger capacity and lower cost, but shorter P/E lifespan.

- **pSLC** (pseudo SLC): based on MLC Flash, but stores only 1 bit per cell instead of 2 bits. Because it stores one bit per cell like SLC but is not true SLC, it is called pSLC. Following this principle, using MLC as pSLC halves the storage space while typically increasing endurance to about 30,000–50,000 P/E cycles.

### eMMC Erase/Write Mechanism

eMMC must be erased before writing, and each cell can endure only a limited number of erase/write cycles. eMMC writes by page and erases by block (24.75 MB). The smallest write unit is one page: even writing only one byte occupies a full page (16 KB). eMMC does not support in-place overwrite; every write goes to a new block, and if no free block is available, blocks containing invalid data must be erased in their entirety before new files can be written. Common parameters are as follows:

- **P/E** (Program/Erase Count): program/erase endurance; one of the two durability metrics.

- **TBW** (Total Bytes Written): total bytes written. The value used by manufacturers to define the warranty period; once exceeded, warranty service no longer applies. One of the two durability metrics.

- **FW** (Firmware): the internal controller of an eMMC is a programmable controller and therefore requires firmware; the corresponding firmware is pre-flashed by the storage manufacturer before shipment.

- **WA** (Write Amplification): the ratio of physical data actually written to the flash to the data written by the host, i.e., flash data written ÷ host data written = write amplification.

- **GC** (Garbage Collection): NAND media is written by page and erased by block; garbage collection reclaims blocks containing invalid data.

### eMMC Lifespan Estimation Method

Maximum writable capacity of the eMMC: nominal capacity * 90% * P/E Cycles / WA

- P/E Cycles is the number of erase/write cycles; select the value according to the flash type. For example, a conservative value for MLC is 3,000 cycles.

- WA is the write amplification factor, calculated as `WA = Flash total write / Host total write`. Health information can usually be obtained via command line.

- Nominal capacity × 90%: the usable capacity after formatting a storage device is generally 90%–95% of the nominal capacity.

### Symptoms of eMMC Wear-Out

When eMMC lifespan is exhausted, the following may occur:

- System fails to boot: data on the eMMC cannot be read correctly.

- Data loss: data on the eMMC may become unwritable or unreadable.

- Slower device: eMMC read/write speed decreases.

Note: failure to boot, data loss, or a slower device is not necessarily caused by eMMC wear-out; wear-out is accompanied by frequent read/write operations in addition to the above symptoms. Analyze each issue based on actual conditions.

### eMMC Health Alert Tool

We hope to help readers build a complete knowledge framework for storage through sharing storage-related knowledge. Meanwhile, we have developed a program for monitoring eMMC health, helping customers obtain information early during product development and take appropriate measures. The program monitors and alerts on eMMC write volume, lifespan, and bad blocks.

- Monitor the customer's daily write volume to the eMMC. If the daily write volume is estimated to be too high and continued use would fall short of the expected service life, notify the user promptly.

- Monitor eMMC lifespan and notify the user promptly when it is exhausted.

- Monitor eMMC bad blocks and notify the user promptly if the number of bad blocks increases.

For details, refer to the document below:

[eMMC Health Monitoring Tool](https://forlinx-book.yuque.com/wl9002/mut8zp/ium0kthwnq681w1z)

### eMMC Usage Optimization Measures

During actual product development, based on the characteristics above, the following optimization measures can be applied at the application design stage to extend eMMC lifespan and ensure product stability.

- Application optimization with caching: for small amounts of data, buffer the data temporarily and write it to the eMMC only after a certain amount has accumulated. When writing files, accumulate a certain number of bytes (for example, multiple pages) before flushing the data to disk.

- Avoid opening and writing files with direct disk-flush mode where possible; rely on the file system's self-managed flush mechanism instead. Typically, flushing is triggered when the file occupies 30% of total memory or after more than 300 seconds. Especially in scenarios with frequent file modifications, if abnormal power loss causing data loss is a concern, consider adding a supercapacitor so that cached data can be flushed promptly when a power-down signal is detected.

- Move frequent write operations to external storage to ensure the reliability of system files. Change the application data storage medium, preferring a hard disk, followed by external devices such as TF cards and USB flash drives; note that TF cards and USB flash drives also have lifespan and connection limitations.

- Write large amounts of temporary data to `/tmp` (tmpfs is backed by DDR) and move the data away promptly.

- Increase the eMMC capacity to improve product durability.

- For products requiring a long service life, consider a pSLC storage solution. Such solutions increase cost and require customization; they may be used in specific cases but are generally not recommended.
