# OK3568 4.19.206 Buildroot Adding the PCIe-to-Ethernet RTL8111H Driver (Single Port)

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Disclaimer
The copyright of this manual is owned by Forlinx Embedded Technology Co., Ltd. Without the written permission of the Company, no entity or individual has the right to copy, distribute, or reproduce any part of this manual in any form. Violators will be held legally liable.

All services provided by Forlinx Embedded Co., Ltd. are intended to assist users in accelerating the development of their products. Any programs, documents, test results, solutions, support, and other materials and information provided during the service process are for reference only. Users have the right not to use them or to modify them for their own reference. The company does not provide any guarantees regarding completeness, reliability, etc. The company shall not be held liable for any special, incidental, or indirect losses incurred by users during their use for any reason.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 2025/05/30 | V1.0 | Initial release |

## Requirements
+ In a project, the two native Gigabit Ethernet ports on the OK3568 are insufficient, so an additional Gigabit Ethernet port is needed. This document uses a PCIe single-port Gigabit Ethernet RTL8111H as an example.

## 1. Add the Source Code to the Kernel
The RTL8111H is compatible with the RTL8168, so the source files added below are for the 8168. First copy the `r8168` folder into `OK3568-linux-source/kernel/drivers/net/ethernet/realtek/`.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/expanded-ethernet/ok3568-4-19-206-buildroot-adding-the-pcie-to-ethernet-rtl8111h-driver-en/d28_img001.png)

Add the following line at the end of the `Makefile` in that folder: `obj-y += r8168/`, as shown below.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/expanded-ethernet/ok3568-4-19-206-buildroot-adding-the-pcie-to-ethernet-rtl8111h-driver-en/d28_img002.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/expanded-ethernet/ok3568-4-19-206-buildroot-adding-the-pcie-to-ethernet-rtl8111h-driver-en/d28_img003.png)

## 2. Modify the Makefile in the 8168 Folder
Enter the `r8168` folder and modify its `Makefile` as follows:

```makefile
obj-y := r8168.o

r8168-objs := r8168_n.o r8168_asf.o rtl_eeprom.o rtltool.o
```

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/expanded-ethernet/ok3568-4-19-206-buildroot-adding-the-pcie-to-ethernet-rtl8111h-driver-en/d28_img004.png)

## 3. Modify the Configuration File
Go to `OK3568-linux-source/kernel/arch/arm64/configs` and change `# CONFIG_NET_VENDOR_REALTEK is not set` in `OK3568-C-linux_defconfig` to `CONFIG_NET_VENDOR_REALTEK=y`.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/expanded-ethernet/ok3568-4-19-206-buildroot-adding-the-pcie-to-ethernet-rtl8111h-driver-en/d28_img005.png)

## 4. Flash
Go to the source root directory, run `./build.sh kernel`, wait for the build to finish, and flash `boot.img` to the development board.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/expansion-interface-solution/expanded-ethernet/ok3568-4-19-206-buildroot-adding-the-pcie-to-ethernet-rtl8111h-driver-en/d28_img006.png)

## 5. Annex
[r8168-8.050.03.tar.zip](https://forlinx-book.yuque.com/attachments/yuque/0/2025/zip/45576790/1748588557755-77afd6a5-1648-4d99-8d54-0004166662d3.zip)
