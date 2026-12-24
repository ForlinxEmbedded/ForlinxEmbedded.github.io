# eMMC Service Life and Related Information

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 07/02/2025 | V1.0 | Initial release |


## Overview

This document describes eMMC lifetime characteristics, related information, and design considerations for product service life.

## 1. Basic eMMC Information

In some embedded development scenarios, applications frequently read and write data. Frequent reads and writes can cause storage media failures such as boot failure or data loss. This document covers the physical characteristics of storage media, the erase/write mechanism, the eMMC health monitoring tools provided by Forlinx, and application optimization measures.

The mainstream storage media used in embedded scenarios are eMMC and NAND. The difference is that an eMMC combines NAND Flash and a NAND Flash controller in a single package. The controller handles bad block management, ECC verification, wear leveling, data retention, and address management/mapping. The physical characteristics and erase/write mechanism of eMMC mean that frequent reads and writes can eventually exhaust its service life.

### 1.1 Physical Limitations

eMMC service life is generally defined as the total number of full erase/write cycles across all storage blocks. Because eMMC performs internal wear leveling, its lifetime typically refers to the total number of program/erase cycles the storage blocks can endure. This lifetime is limited by the physical characteristics of the NAND Flash cells inside the eMMC. Different NAND Flash types differ in endurance and performance: SLC has the highest endurance, while TLC and QLC have lower endurance. For example, MLC typically supports 3000 to 5000 P/E cycles, while TLC supports approximately 1000 to 3000 cycles. In embedded designs, low-capacity devices are usually SLC or MLC, and high-capacity devices are usually TLC.

1. **SLC (Single-Level Cell):** Fast, long-lived, expensive; theoretical endurance around 100,000 P/E cycles.
2. **MLC (Multi-Level Cell):** Relatively fast and long-lived, relatively expensive; theoretical endurance 3000-5000 cycles.
3. **TLC (Trinary-Level Cell):** Slower, shorter-lived, lowest cost; theoretical endurance 1000-3000 cycles.
4. **QLC (Quad-Level Cell):** Larger capacity and lower cost, but shorter P/E life.
5. **pSLC (pseudo SLC):** Based on MLC Flash but stores only 1 bit per cell instead of 2. Because it stores one bit per cell like SLC without being true SLC, it is called pSLC. Using MLC as pSLC halves the available storage capacity but typically increases endurance to around 30,000-50,000 cycles.

### 1.2 eMMC Erase/Write Mechanism

eMMC must be erased before writing, and each cell can endure only a limited number of erase cycles. Writes occur by page and erases occur by block; the smallest write unit is one page, so writing even a single byte occupies a full page. eMMC does not support in-place overwrites: every write goes to a new block, and if no free blocks are available, invalid data must be erased as a whole block before new data can be written. Common parameters:

1. **P/E (Program/Erase Count):** Program/erase endurance; one of the two durability metrics.
2. **TBW (Total Bytes Written):** Total bytes written; the threshold used by manufacturers to define the warranty period. One of the two durability metrics.
3. **FW (Firmware):** The eMMC internal controller is firmware-programmed; the manufacturer flashes the corresponding firmware before shipment.
4. **WA (Write Amplification):** Ratio of physical data written to Flash divided by host data written.
5. **GC (Garbage Collection):** Reclaims invalid pages by erasing whole blocks, since NAND is written by page and erased by block.

### 1.3 Estimating eMMC Service Life

Maximum total host write capacity: `Nominal capacity × 90% × P/E Cycles / WA`

1. `P/E Cycles`: program/erase endurance, selected according to the NAND type (for MLC, a conservative value is 3000 cycles).
2. `WA`: write amplification factor, calculated as `WA = Flash total write / Host total write`. Health information can generally be obtained via a CMD command.
3. `Nominal capacity × 90%`: usable capacity of a storage device is generally 90%-95% of the nominal capacity.

Example — 16 GB eMMC:

- Without application-level control, WA is typically 5-6.
- With good application optimization, WA can be kept below 2 (use 2 for estimation).

```text
No optimization:  16G * 90% * 3000 / 6  =  7200G   → 1G/day = 7200 days ≈ 19.7 years
Optimized:        16G * 90% * 3000 / 2  = 21600G   → 1G/day = 21600 days ≈ 59.1 years
```text
#### Calculating the Write Amplification Factor

Obtain `Flash total write` and `Host total write` from the eMMC health information. Most eMMCs expose health information through a CMD command, though commands and output formats differ by brand.

Taking Longsys as an example, CMD56 returns eMMC health information:

![Longsys eMMC health information via CMD56](https://cdn.nlark.com/yuque/0/2024/png/45387297/1725957561809-9d315c6d-7e19-4782-b329-d07c51044e1c.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_13%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10)

`WAI = Flash total write / Host total write`

Forlinx provides applications for reading eMMC health information:

1. [3568-FORESEE.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2025/zip/40395721/1738891460976-64ec5288-1aeb-45cc-bc05-8963a1cfe39b.zip)
2. [3568-Sandisk.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2025/zip/40395721/1738891460962-cbbd1d1e-6a83-491a-973c-477eaaefb893.zip)

Sample output:

![eMMC health tool output](https://cdn.nlark.com/yuque/0/2024/png/45387297/1725957457049-4d1d7791-50c9-40a9-9294-56295bd49273.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_12%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10)

`WAI = 7972 / 1718 = 4.64`

Run your system under realistic conditions for a period of time, read the eMMC health information, calculate the write amplification factor, and then estimate the service life more accurately.

## 2. Issues When eMMC Life Is Exhausted

When eMMC life is exhausted, the following issues may occur:

1. **The system fails to boot:** data on the eMMC cannot be read correctly.
2. **Data loss:** data cannot be written to or read from the eMMC.
3. **The device slows down:** eMMC read/write speed decreases.

> **Note:** A boot failure, data loss, or slowdown does not necessarily mean eMMC life is exhausted; exhaustion is accompanied by heavy, frequent read/write activity. Analyze each actual issue on its own merits.

## 3. eMMC Health Alert Tool

In addition to sharing storage knowledge, Forlinx has developed a program that monitors eMMC health to help customers obtain information early during product development and take appropriate action. The program monitors eMMC write volume, service life, and bad blocks, and issues alerts:

1. Monitor daily eMMC writes; if daily writes are too high to meet the expected service life, alert the user promptly.
2. Monitor eMMC life and alert the user when it is exhausted.
3. Monitor eMMC bad blocks and alert the user if the bad block count increases.

> **Tip:** The health alert tool will be progressively included in Forlinx user documentation packages for each platform. For early deployment, contact your sales engineer.

## 4. Optimization Measures for eMMC Usage

During product development, apply the following measures at the application design stage to extend eMMC service life and ensure product stability:

1. **Optimize the application and add caching.** For small data writes, stage the data in a cache and flush it to eMMC once a threshold is reached. Accumulate several pages of data before writing to disk.
2. **Avoid direct-to-disk file writes.** Prefer the file system's managed flush mechanism, which typically triggers when cached file data reaches about 30% of total memory or after more than 300 seconds. Especially for scenarios with frequent file modifications, if abnormal power loss is a concern, consider adding a supercapacitor so cached data can be flushed when a power-down signal is detected.
3. **Move frequent write operations to external storage.** Change the application data storage medium to protect system file reliability: prefer an NVMe/SATA drive, followed by a TF card or USB drive (note that TF cards and USB drives also have lifetime and connection issues).
4. **Write large amounts of temporary data to `/tmp`** (tmpfs backed by DDR) and move the data away promptly.
5. **Increase eMMC capacity** to improve product endurance.
6. **Use pSLC storage** for products with long service-life requirements. This increases cost and requires customization; use it only in specific cases and generally avoid it.
