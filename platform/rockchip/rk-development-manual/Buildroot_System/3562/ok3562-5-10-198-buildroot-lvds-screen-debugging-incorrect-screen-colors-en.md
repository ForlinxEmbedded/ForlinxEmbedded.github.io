# OK3562 5.10.198 Buildroot LVDS Screen Debugging - Incorrect Screen Colors

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 23/08/2024 | V1.0 | Initial release |

## 1. Introduction

The ferrite beads on the carrier board can affect the displayed colors of the screen.

## 2. Issue

During LVDS screen debugging, the display colors are abnormal after the screen parameters have been modified correctly, and it has been verified that the problem is unrelated to the JEIDA or VESA format of the LVDS signal.

![Abnormal LVDS screen colors](https://cdn.nlark.com/yuque/0/2024/png/45576790/1724121940583-56317c14-96e9-49c6-b0de-04444bfa46dd.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_36%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp%2Fresize%2Cw_937%2Climit_0)

This color issue is related to the hardware ferrite beads. Replacing the ferrite beads with 0-ohm resistors restores normal colors.

![Ferrite bead location on the carrier board](https://cdn.nlark.com/yuque/0/2024/jpeg/45576790/1724122126905-c226ce97-ce6f-440b-b011-6d6fd7769d1f.jpeg?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_55%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp%2Fresize%2Cw_937%2Climit_0%2Finterlace%2C1)

![Normal screen colors after replacing the ferrite beads](https://cdn.nlark.com/yuque/0/2024/png/45576790/1724122203978-8f77ad97-3089-4eef-9fd9-755fe5f46588.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_25%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp%2Fresize%2Cw_888%2Climit_0)
