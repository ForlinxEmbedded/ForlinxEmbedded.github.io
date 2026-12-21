# OK3568 4.19.206 Buildroot Adding the PCIe-to-Ethernet Driver for the RTL8111H

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 30/05/2025 | V1.0 | Initial release |

## Adding PCIe-to-NIC Driver 81111H

In the project, the 3568 two-channel native gigabit network port is not enough, and the gigabit network port needs to be expanded. This manual takes the pcie expansion of the single-channel gigabit network rtl8111H as an example.

**1. Add Source Code to the Kernel**

Since the 8111H is compatible with the 8168, the source code files to be added are for the 8168 driver. First, copy the r8168 folder to OK3568-linux-source/kernel/drivers/net/ethernet/realtek/.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_Adding_PCIe_to_NIC_Driver_81111H/1748587944609_cfed8fe9_de5b_47a1_be9a_0aa3ae9bbd78.png)

Then, add the line obj-y += r8168/ at the end of the Makefile in this folder, as shown in the figure below.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_Adding_PCIe_to_NIC_Driver_81111H/1748588043950_ada267b2_8492_4a01_b943_a0acf8d42505.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_Adding_PCIe_to_NIC_Driver_81111H/1748588060026_0facf08f_3a5f_47aa_b8fa_8ebc534407c2.png)

**2\. Modify the Makefile in the 8168 Folder**

Enter the r8168 folder and modify the Makefile inside as follows:

obj-y := r8168.o

r8168-objs := r8168_n.o r8168_asf.o rtl_eeprom.o rtltool.o

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_Adding_PCIe_to_NIC_Driver_81111H/1748588375209_a7a5e7cd_0feb_4db8_bef3_72ec0cac4adc.png)

**3\. Modify the Configuration File**

Navigate to OK3568-linux-source/kernel/arch/arm64/configs/ and change the line # CONFIG_NET_VENDOR_REALTEK is not set in OK3568-C-linux_defconfig to:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_Adding_PCIe_to_NIC_Driver_81111H/1748588439867_0af25406_4b2d_45a2_a388_9ae98206fe8d.png)

**4\. Compile and Flash**

Enter the source code directory, execute ./build.sh kernel, wait for the compilation to complete, and then flash boot.img to the development board.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_Adding_PCIe_to_NIC_Driver_81111H/1748588492646_434f39bd_da6d_4933_b10f_5e43e7e6a8b0.png)

**5\. Attachments**

[r8168-8.050.03.tar.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2025/zip/45576790/1748588557755-77afd6a5-1648-4d99-8d54-0004166662d3.zip)
