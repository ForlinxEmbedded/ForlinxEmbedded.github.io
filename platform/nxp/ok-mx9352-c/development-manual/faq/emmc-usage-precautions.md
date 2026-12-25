# eMMC Usage Precautions

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document applies to eMMC storage on Forlinx devices, including the OKMX93xx series. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 07/05/2025 | V1.0 | Initial Version |

## Overview

Basic eMMC information and optimization measures to prevent eMMC failures caused by frequent data writes in applications.

## eMMC Basics

In some embedded system development scenarios, applications need to read and write data. Frequent reading and writing may cause storage media failures such as boot failure or data loss. This document covers the physical characteristics and erase/write mechanism of storage media, the eMMC health monitoring tool provided by Forlinx, and application optimization measures.

The mainstream storage media commonly used in embedded scenarios are eMMC and NAND. The difference is that an eMMC combines NAND Flash and a NAND Flash controller in one package. The controller mainly handles bad block management, ECC verification, wear leveling, data retention, and address management/mapping. The physical characteristics and erase/write mechanism of eMMC itself cause its lifespan to be exhausted under frequent reads and writes.

### Physical Limitations

eMMC lifespan is usually defined as the total number of cycles in which all storage blocks are erased and written once in rotation. Because eMMC has built-in wear leveling, its lifespan generally refers to the total number of erase/write cycles that all storage blocks can endure. Lifespan exhaustion is mainly due to physical limitations: the NAND Flash cells inside have a limited number of program/erase cycles. Different NAND Flash types such as SLC, MLC, TLC, and QLC differ in endurance and performance. Typically, TLC and QLC have fewer program/erase cycles, while SLC has more but is more expensive. For example, MLC endurance is usually 3,000 to 5,000 cycles, while TLC endurance is approximately 1,000 to 3,000 cycles. In embedded systems, low-capacity storage is generally SLC or MLC, and high-capacity storage is generally TLC.

- **SLC** (Single-Level Cell): Fast, long-lived, expensive, with a theoretical endurance of about 100,000 cycles.
- **MLC** (Multi-Level Cell): Relatively fast, long-lived, relatively expensive, with a theoretical endurance of 3,000–5,000 cycles.
- **TLC** (Trinary-Level Cell): Relatively slow, shorter-lived, cheapest, with a theoretical endurance of 1,000–3,000 cycles.
- **QLC** (Quad-Level Cell): Larger capacity and lower cost, with the disadvantage of shorter P/E lifespan.
- **pSLC** (pseudo SLC): Based on MLC Flash, but stores only 1 bit per cell instead of 2 bits. Since it stores one bit per cell like SLC but is not true SLC, it is called pSLC. Using MLC as pSLC halves the storage capacity and typically increases endurance to about 30,000–50,000 cycles.

### eMMC Erase/Write Mechanism

eMMC must be erased before writing, and each cell can only endure a limited number of erase/write cycles. eMMC writes by page and erases by block. The smallest write unit each time is one page; even if only 1 byte is written, it occupies a full page. eMMC does not support in-place overwrite: every write goes to a new block; if no free blocks are available, invalid data blocks must be erased as a whole before new files can be written. Commonly used parameters are as follows:

- **P/E** (Program/Erase Count): Erase/write endurance, one of the two durability indicators.
- **TBW** (Total Bytes Written): Total bytes written, the value used by manufacturers to define the warranty period; once this write volume is exceeded, warranty service no longer applies. One of the two durability indicators.
- **FW** (Firmware): Because the internal eMMC controller is a software-programmed controller, it requires firmware, which is pre-flashed by the storage manufacturer before shipment.
- **WA** (Write Amplification): The ratio of actual physical data written to host data written, i.e., Flash total write ÷ host total write.
- **GC** (Garbage Collection): NAND media is written by page and erased by block; garbage collection reclaims blocks containing invalid data.

### eMMC Lifespan Estimation

Maximum writable capacity of the eMMC: nominal capacity * 90% * P/E Cycles / WA

- `P/E Cycles` is the number of erase/write cycles; choose the value according to the NAND type, for example, a conservative 3,000 cycles for MLC.
- `WA` is the write amplification factor, calculated as `WA = Flash total write / Host total write`. Health information can generally be obtained via commands.
- Nominal capacity x 90%: the usable capacity after card initialization is generally 90%–95% of the nominal capacity.

### Symptoms of eMMC Lifespan Exhaustion

When eMMC lifespan is exhausted, the following may occur:

- The system fails to boot because data on the eMMC cannot be read correctly.
- Data loss: data on the eMMC may fail to be written or read.
- The device slows down: eMMC read/write speed decreases.

> **Note:** Boot failure, data loss, or a slow device is not necessarily caused by eMMC lifespan exhaustion. Lifespan exhaustion is accompanied by frequent read/write operations on the data. Analyze each actual problem specifically.

### eMMC Health Alert Tool

In addition to sharing storage knowledge to help build a complete storage knowledge framework, Forlinx has developed a program for monitoring eMMC health so customers can obtain early information during product development and take appropriate measures. The program monitors and alerts on eMMC write volume, lifespan, and bad blocks:

- Monitor the customer's daily eMMC write volume; if the daily write volume is too high and continued use will not meet the expected service life, alert the user promptly.
- Monitor eMMC lifespan and alert the user promptly when it is exhausted.
- Monitor eMMC bad blocks and alert the user promptly if bad blocks increase.

> **Note:** Contact our sales staff or technical support engineers to obtain this tool.

### eMMC Usage Optimization Measures

In actual product development, based on the characteristics above, the following optimization measures can be applied during the application design phase to extend eMMC lifespan and ensure product stability:

- Optimize the application by adding a cache design. For small amounts of data, it is recommended to buffer them temporarily and write them to eMMC only after a certain amount has accumulated. When writing files, accumulate a certain number of bytes (for example, multiple pages) before flushing to disk.
- Avoid opening and writing files with direct-to-disk mode whenever possible; use the file system's self-managed flushing mechanism instead. Generally, flushing is triggered when the file occupies 30% of total memory or after more than 300 seconds. In scenarios with frequent file modifications, if you are concerned about data loss due to unexpected power failure, consider adding a supercapacitor to flush cached data when a power-loss signal is detected.
- Move frequent write operations to external storage to keep system files reliable. Prefer a hard disk for application data storage, followed by external storage such as a TF card or USB flash drive; TF cards and USB drives also have lifespan and connection issues.
- Write large amounts of temporary data to `/tmp` (tmpfs uses DDR storage) and transfer the data away promptly.
- Increase eMMC capacity to improve product durability.
- For products with long lifespan requirements, adopt a pSLC storage solution. Such solutions increase cost and require customization; they can be used in specific cases but are generally not recommended.
