# OKMX9352 Linux 6.1.36 Kernel and Device Tree Modification

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the OKMX9 series platforms running the Linux 6.1.36 operating system. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## 1. Introduction

When pin multiplexing is involved, you need to adjust the function of each pin by modifying the device tree. For example, if the LCD interface is not used on your custom board, its pins can be multiplexed as GPIO, SPI, I2C, or other interfaces to connect other devices. The OKMX9 series includes several SoM variants; most procedures are identical or similar, differing only in the kernel configuration file and device tree file used for compilation. These files are located in the kernel source code, and the SDK package can be found in the user materials at: **OK-MX9352-C_Linux6.1.36+Qt6.5.0_User Materials_RX\Linux\Source\OKMX93-linux-sdk.tar.bz2**.

This document describes the configuration file and device tree names used by each OKMX9 series SoM; these details are not repeated in the individual operation procedures. If you have any questions, please contact our technical support via the link below.

[Technical Support](https://forlinx-book.yuque.com/okypkp/okmx93/zn9hhl2gycbqk6q2)

## 2. Kernel Configuration Files

The kernel source structure is similar across variants. When compiling the kernel, the specified configuration file determines which drivers are built into the kernel. The kernel configuration files of the OKMX9 series are listed below:

| Product | Configuration File |
| --- | --- |
| FETMX9352-C SoM | OK-MX93-C_defconfig |
| ... | ... |

## 3. Device Tree Modification

All device tree files used by the OKMX9 series are located in the SDK under **OKMXxx-linux-kernel/arch/arm64/boot/dts/freecale**. Source files use the `.dts` extension and compiled images use the `.dtb` extension. Taking the FETMX9352-C SoM and OKMX9352-C development board as an example, the corresponding device tree is **OKMX93-linux-kernel/arch/arm64/boot/dts/freecale/OK-MX93-C.dts**. For other platforms, refer to the table below:

| Product | Configuration | Device Tree |
| --- | --- | --- |
| FETMX9352-C SoM | 1G DDR + 8G eMMC | OK-MX93-C.dts |
| ... | ... | ... |

> **Note:** The V1.1 and V2.1 versions of the OKMX9352-C development board differ slightly in the backlight pin. This change is related only to the carrier board, not the SoM. In the Linux 6.1.36 kernel, `OK-MX93-C.dts` supports the V2.0 development board by default. If you are using a V1.1 carrier board, please use `OK-MX93-C-V1-1.dts`.
