# OK1028A-C Ubuntu 20.04 Enabling and Verifying ECC

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Forlinx LS1028 platform. Other platforms may also reference it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 29/07/2025 | V1.0 | Initial Version |

## 1. Test Environment

System: Ubuntu 20.04 + Linux 5.10.35; Hardware: OK1028-C SoM with soldered DDR, part number 1110402127

## 2. Application Scenario

A customer is developing a train control system and a train data transmission gateway based on the Forlinx 1028 platform. The control system manages various functions on the train, and the product must meet rail safety standards, requiring a controller with ECC support; therefore the customer needs LS1028 to support DDR ECC.

## 3. Verification Procedure

### 3.1 Enabling DDR ECC

Note: LS1028A is little-endian; pay attention when setting registers.

Big-Endian and Little-Endian are two different byte storage orders in computers; they differ in how multi-byte data (such as integers) is arranged in memory.

| **Type** | **MSB Location** | **LSB Location** | **Address Increasing Direction ->** |
| --- | --- | --- | --- |
| **Big-Endian** | **Low address** (start address) | **High address** | 0x11 0x22 0x33 0x44 |
| **Little-Endian** | **High address** | **Low address** (start address) | 0x44 0x33 0x22 0x11 |

In section 11.4.8 DDR SDRAM control configuration (DDR_SDRAM_CFG), both bit 2 and bit 29 must be enabled to turn on DDR ECC.

Modify `.sdram_cfg[0]` of the `ddr_cfg_regs static_1600` structure in `components/firmware/atf/plat/nxp/soc-ls1028a/ls1028ardb/ddr_init.c` to `0x650C0004`.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu20_04/ok1028a-c-ubuntu20-04-enabling-and-verifying-ecc/1753759695224_fd72d7fa_7664_48a6_8bb1_5fd434c44b67.png)

### 3.2 Verifying ECC Functionality

You can determine whether DDR ECC is enabled from the boot log; as shown in the figure, ECC is enabled.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu20_04/ok1028a-c-ubuntu20-04-enabling-and-verifying-ecc/1753759695468_e0d74514_270a_4b34_b515_b58c10bcf5e2.png)

Refer to the LS1028 TRM, section 11.4 DDR register descriptions, for the following important registers:

11.4.8 DDR SDRAM control configuration (DDR_SDRAM_CFG), address `0x1080110`;

11.4.65 Memory data path error injection mask high (DATA_ERR_INJECT_HI), address `0x1080e00`;

11.4.66 Memory data path error injection mask low (DATA_ERR_INJECT_LO), address `0x1080e04`;

11.4.67 Memory data path error injection mask ECC (ECC_ERR_INJECT), address `0x1080e08`;

11.4.71 Memory error detect (ERR_DETECT), address `0x1080e40`;

11.4.77 Single-Bit ECC memory error management (ERR_SBE), address `0x1080e58`.

Setting the two registers 11.4.65 DATA_ERR_INJECT_HI and 11.4.66 DATA_ERR_INJECT_LO injects a 1-bit error into memory. Before injecting the error, enable bit 23 of 11.4.67 ECC_ERR_INJECT.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu20_04/ok1028a-c-ubuntu20-04-enabling-and-verifying-ecc/1753759695720_2839a0a8_1502_4cfb_8e57_823915e553b3.png)

You can then read 11.4.71 ERR_DETECT to check whether the 1-bit error was detected.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu20_04/ok1028a-c-ubuntu20-04-enabling-and-verifying-ecc/1753759696061_bc2542e7_adf1_48c2_aa0a_bb10dd031c47.png)

As shown in the figure, bit 0 of Memory error detect (ERR_DETECT) is 1, indicating that a memory error was detected.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu20_04/ok1028a-c-ubuntu20-04-enabling-and-verifying-ecc/1753759696325_4691df8a_3bda_47c4_94ae_78f9d7b92d66.png)

You can also notice that bit 29 is 1 as well

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu20_04/ok1028a-c-ubuntu20-04-enabling-and-verifying-ecc/1753759696586_d5438628_ab23_468f_a46d_488d97b683ca.png)

which means the threshold configured in ERR_SBE has been exceeded.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu20_04/ok1028a-c-ubuntu20-04-enabling-and-verifying-ecc/1753759696839_804cb524_0002_4dab_8962_ccbff6416bd9.png)

The threshold can be set in bits 8–15 of 11.4.77 Single-Bit ECC memory error management (ERR_SBE); bits 24–31 show how many single-bit errors have been recorded in total.

Once DATA_ERR_INJECT_HI and DATA_ERR_INJECT_LO inject 1-bit errors into memory, the kernel continuously reads and writes DDR, so the SBEC counter in bits 24–31 of ERR_SBE keeps updating.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu20_04/ok1028a-c-ubuntu20-04-enabling-and-verifying-ecc/1753759697114_467dbd57_e186_4af6_a2b7_cb3b84da78d8.png)

You can write specific data to a specific DDR address and read it back to check whether it matches, thereby determining whether that data bit was corrected.

![](https://assets.forlinx.net/docs_assets/images/platform/nxp/ls-development-manual/OK1028A_C/Ubuntu20_04/ok1028a-c-ubuntu20-04-enabling-and-verifying-ecc/1753759697367_d7fd3605_cf80_4b54_b39e_453d8cfc9c7a.png)

Conclusion: The above operations prove that DDR ECC is enabled and can correct memory bit errors.

### 3.3 Customer Usage

Customers can use firmware with DDR ECC enabled, set the threshold in bits 8–15 of register `0x1080e58`, and periodically check whether bit 29 of `0x1080e40` is 1 to determine whether bit flips in DDR exceed the threshold, thus judging DDR stability.
