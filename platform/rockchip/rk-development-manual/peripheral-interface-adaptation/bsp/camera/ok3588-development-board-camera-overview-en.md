# OK3588 Development Board Camera Overview

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 29/01/2026 | V1.0 | Initial release |

## Overview

This document primarily serves to introduce the specifications of the five cameras in the OK3588 Linux 5.10.209 kernel version.

# OK3588 Camera Display Link Relationship
The following links are based on the device tree.

+ **cam1 (ov13855)**  
mipi_dcphy0 → i2c3 → csi2_dcphy0 → mipi0_csi2 → rkcif_mipi_lvds → rkcif_mipi_lvds_sditf → rkisp0_vir0
+ **cam2 (ov13855)**  
mipi_dcphy1 → i2c4 → csi2_dcphy1 → mipi1_csi2 → rkcif_mipi_lvds1 → rkcif_mipi_lvds1_sditf → rkisp0_vir1
+ **cam3 (ov5645)**  
csi2_dphy0_hw → i2c7 → csi2_dphy0 → mipi2_csi2 → rkcif_mipi_lvds2 → rkcif_mipi_lvds2_sditf
+ **cam4 (ov5645)**  
csi2_dphy1_hw → i2c3 → csi2_dphy4 → mipi4_csi2 → rkcif_mipi_lvds4 → rkcif_mipi_lvds4_sditf
+ **cam5 (ov5645)**  
csi2_dphy1_hw → i2c4 → csi2_dphy5 → mipi5_csi2 → rkcif_mipi_lvds5 → rkcif_mipi_lvds5_sditf

Note:

csi2_dphy1_hw is not written separately in the device tree of cam5 because cam4 and cam5 share csi2_dphy1_hw.


# Camera Instructions
Reference Document: sdk\docs\cn\Common\ISP\ISP30\Rockchip_Driver_Guide_VI_CN_v1.1.3.pdf

Refer primarily to the following sections

  
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/camera/ok3588-development-board-camera-overview-en/1769658166293_3446fe69_ab72_4e1c_aa43_6a992ae3fa50.png)

1. cam1 and cam2 instructions
The dcphy of rk is described below.
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/camera/ok3588-development-board-camera-overview-en/1769658184650_c8b2447a_265c_41ed_ba3c_4813139619f3.png)  
For OK3588, we choose to use all dcphys as dphys. cam1 and cam2 use dcphy0 and dcphy1 respectively.
2. cam3  
The ![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/camera/ok3588-development-board-camera-overview-en/1769658204767_4e4022e2_83a6_4267_b941_8271e5c70441.png)cam3 hardware uses the **full_mode** mode of dphy0_hw, but the software is only configured for 2 lanes.
The node name used in the software is "csi2_dphy0"

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/camera/ok3588-development-board-camera-overview-en/1769658478046_18c99c8d_12ee_44db_a795_e1fa05129d3a.png)  
Hardware Correspondence
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/camera/ok3588-development-board-camera-overview-en/1769658294791_9e046f65_e390_4822_838d_00bba1bb2084.png)

3. Can4, Cam5 Description
Cam4 and cam5 share the same hardware, dphy2_hw, in **spilt_mode** mode.
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/camera/ok3588-development-board-camera-overview-en/1769658308208_cd6f992d_88db_45cd_a9e3_7c7185b4e0be.png)

The node names used in the software are "csi2_dphy4" and "csi2_dphy5",

The hardware uses 0, 1 lane and 2, 3 lane of dphy2_hw respectively.
![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/camera/ok3588-development-board-camera-overview-en/1769658378225_44ae80f2_c1ac_4ba2_aebd_fa5b3ab6e22f.png)


# Description of the number of camera lanes
| No. | Camera Model | Number of Lanes Configured in Software | Number of Lanes Connected to Hardware |
| --- | --- | --- | --- |
| cam1 | ov13855 | 4 | 4 |
| cam2 | ov13855 | 4 | 4 |
| cam3 | ov5645 | 2 | 4 |
| cam4 | ov5645 | 2 | 2 |
| cam5 | ov5645 | 2 | 2 |
