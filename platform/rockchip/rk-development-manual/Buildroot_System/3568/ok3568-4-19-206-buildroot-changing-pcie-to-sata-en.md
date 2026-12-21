# OK3568 4.19.206 Buildroot Changing PCIe to SATA

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## Method to Modify PCIe to SATA Function

### Hardware Requirements

FIT-PCIE-SATA V1.0 adapter board (converts PCIe 2.0 interface to dual SATA 2.0 ports)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_PCIe_to_SATA_Function_Modification_Method/1719647161368_b8033fb6_0f7c_4f04_88b0_8841bc918546.jpeg)

### Software Configuration

**Modify Device Tree**

**OK3568-linux-source/kernel/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi**

**Note: Red text indicates fields to be modified or manually added**

Turn off pcie 2.0 function and add SATA function description

\&pcie2x1 {

    reset-gpios = <&gpio0 RK_PB6 GPIO_ACTIVE_HIGH>;
    
    vpcie3v3-supply = <&vcc3v3_sys>;
    
    status = "<font style="color:#FF0000;">disabled</font>";

};

<font style="color:#FF0000;">\&sata2 {</font>

<font style="color:#FF0000;">	status = "okay";</font>

<font style="color:#FF0000;">	assigned-clock-rates = \<24000000>;</font>

<font style="color:#FF0000;">};</font>

Modify the default configuration file**

**/OK3568-linux-source/kernel/arch/arm64/configs/OK3568-C-linux_defconfig**

**Add the followings:**

<font style="color:#FF0000;">CONFIG_ATA=y </font>

<font style="color:#FF0000;">CONFIG_SATA_AHCI=y </font>

<font style="color:#FF0000;">CONFIG_SATA_AHCI_PLATFORM=y </font>

<font style="color:#FF0000;">CONFIG_PHY_ROCKCHIP_NANENG_COMBO_PHY=y</font>

**Execute the./build. sh kernel in the/OK3568-linux-source directory.**

Separately flash /OK3568-linux-source/kernel/boot.img

## Test

Write data:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_PCIe_to_SATA_Function_Modification_Method/1719647161624_9c4aaf9e_f83d_401a_ae2a_c7d5408982e2.png)

Read data:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_PCIe_to_SATA_Function_Modification_Method/1719647161810_f48384dd_bf03_46db_8468_949c156fa825.png)
