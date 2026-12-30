# eMMC Usage Precautions

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document applies to Forlinx LS series platforms using eMMC storage.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 07/05/2025 | V1.0 | Initial Version |

## Overview

Basic eMMC information and optimization measures for eMMC failures caused by frequent data writes in applications.

## eMMC Basic Information

In some embedded system development scenarios, applications need to read and write data. Frequent read/write operations may cause problems such as failure to boot or data loss on the storage medium. This document introduces the physical characteristics of storage media, erase/write mechanisms, the eMMC health monitoring tool provided by Forlinx, and application-level optimization measures.

The mainstream storage media used in embedded scenarios are eMMC and NAND. The difference is that an eMMC integrates NAND Flash and a NAND Flash controller in one package. The controller mainly handles bad block management, ECC verification, wear leveling, data retention, address management and mapping, etc. The physical characteristics and erase/write mechanism of eMMC itself cause its lifespan to be exhausted under frequent read/write operations.

## Physical Limitations

eMMC lifespan is generally defined by the total number of erase/write cycles across all storage blocks. Since eMMC includes internal wear leveling, its lifespan usually refers to the total number of program/erase cycles all blocks can endure. eMMC wear-out is mainly caused by physical limitations: the NAND Flash cells inside have a limited number of program/erase cycles. NAND Flash endurance refers to the number of times a memory cell can be written. Different NAND Flash types such as SLC, MLC, TLC, and QLC differ in endurance and performance. Typically TLC and QLC have fewer P/E cycles, while SLC has more but is more expensive. For example, MLC endurance is usually 3,000–5,000 cycles, while TLC is about 1,000–3,000 cycles. In embedded applications, low-capacity devices usually use SLC or MLC, and high-capacity devices usually use TLC.

+ **SLC** (Single-Level Cell): fast, long lifespan, expensive, with a theoretical endurance of about 100,000 P/E cycles.
+ **MLC** (Multi-Level Cell): relatively fast, relatively long lifespan, relatively expensive, with a theoretical endurance of 3,000–5,000 cycles.
+ **TLC** (Trinary-Level Cell): relatively slow, shorter lifespan, lowest cost, with 1,000–3,000 cycles.
+ **QLC** (Quad-Level Cell): larger capacity and lower cost, but shorter P/E lifespan.
+ **pSLC** (pseudo SLC): based on MLC Flash, but stores only 1 bit per cell instead of 2 bits. Because it stores one bit per cell like SLC but is not true SLC, it is called pSLC. With MLC used as pSLC, storage space is halved and endurance typically increases to about 30,000–50,000 cycles.

## eMMC Erase/Write Mechanism

eMMC must erase before writing, and each cell can endure only a limited number of erase/write cycles. eMMC writes by page and erases by block. The smallest write unit is one page: even writing a single byte occupies a full page. eMMC does not support in-place overwrite; every write goes to a new block, and if no free block is available, invalid data must be erased at block level before new files can be written. Common parameters are as follows:

+ **P/E** (Program/Erase Count): program/erase endurance; one of the two durability metrics.
+ **TBW** (Total Bytes Written): total bytes written, used by manufacturers to define the warranty period; once exceeded, warranty service no longer applies. The second durability metric.
+ **FW** (Firmware): the internal controller of eMMC is a programmable controller and requires firmware, which is pre-flashed by the storage manufacturer before shipment.
+ **WA** (Write Amplification): the ratio of physical data actually written to the flash to the data written by the host, i.e., flash data written ÷ host data written.
+ **GC** (Garbage Collection): NAND media is written by page and erased by block; garbage collection reclaims blocks containing invalid data.

## eMMC Lifespan Estimation Method

Maximum writable capacity of the eMMC: nominal capacity * 90% * P/E Cycles / WA

+ `P/E Cycles` is the number of program/erase cycles; choose the value according to the flash type, e.g., a conservative value of 3,000 cycles for MLC.
+ `WA` is the write amplification factor, calculated as `WA = Flash total write / Host total write`. Health information can usually be obtained via command line.
+ Nominal capacity x 90%: the usable capacity after formatting a storage device is generally 90%–95% of the nominal capacity.

## Symptoms of eMMC Wear-Out

When eMMC lifespan is exhausted, the following may occur:

+ System fails to boot: data on the eMMC cannot be read correctly.
+ Data loss: data on the eMMC may fail to be written or read.
+ Slower device: eMMC read/write speed decreases.

Note: failure to boot, data loss, or a slower device is not necessarily caused by eMMC wear-out; wear-out is accompanied by frequent read/write operations in addition to the above symptoms. Analyze each issue based on actual conditions.

## eMMC Health Alert Tool

We hope to help readers build a complete knowledge framework for storage through sharing storage-related knowledge. Meanwhile, we have developed a program for monitoring eMMC health, helping customers obtain information early during product development and take appropriate measures. The program monitors and alerts on eMMC write volume, lifespan, and bad blocks.

+ Monitor the customer's daily eMMC write volume; if the daily write volume is too high and continued use would fall short of the expected service life, alert the user promptly.
+ Monitor eMMC lifespan and alert the user promptly when it is exhausted.
+ Monitor eMMC bad blocks and alert the user promptly if bad blocks increase.

Note: contact our sales staff or technical support engineers to obtain this tool.

## eMMC Usage Optimization Measures

During actual product development, based on the characteristics above, the following optimization measures can be applied at the application design stage to extend eMMC lifespan and ensure product stability.

+ Application optimization with caching: for small amounts of data, buffer them in cache and write to eMMC only after a certain amount accumulates. When writing files, accumulate a certain number of bytes (e.g., multiple pages) before flushing to disk.
+ Avoid opening and writing files with direct disk-flush mode where possible; rely on the file system's self-managed flushing mechanism. Typically, flushing is triggered when the file occupies 30% of total memory or after more than 300 seconds. Especially in scenarios with frequent file modifications, if abnormal power-off could cause data loss, consider adding a supercapacitor so cached data can be flushed when a power-loss signal is detected.
+ Move frequent write operations to external storage to preserve system file reliability. Change the application data storage medium: prefer a hard disk, followed by external storage such as a TF card or USB drive; note that TF cards and USB drives also have lifespan and connection issues.
+ Write large amounts of temporary data to `/tmp` (tmpfs uses DDR as its medium) and transfer the data away promptly.
+ Increase eMMC capacity to improve product durability.
+ For products with long lifespan requirements, consider a pSLC storage solution. Such solutions increase cost and require customization; they can be used in specific cases but are generally not recommended.
