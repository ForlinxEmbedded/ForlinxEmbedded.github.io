# OK3562 5.10.198 Buildroot LVDS Display Debugging - Incorrect Screen Colors

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 23/08/2024 | V1.0 | Initial release |


## Overview

When debugging an LVDS display, after the screen parameters are modified as normal, the displayed colors may be abnormal. Verification shows that the color issue is unrelated to the JEIDA or VESA LVDS signal format. This manual provides an alternative troubleshooting approach.

## 1. Introduction

Ferrite beads on the carrier board can affect the display colors of the screen.

## 2. Issue

After the LVDS screen parameters are modified as normal during display debugging, the displayed colors are abnormal, and testing confirms that the issue is unrelated to the JEIDA or VESA LVDS signal format. The color issue is shown below:

![](https://cdn.nlark.com/yuque/0/2024/png/45576790/1724121940583-56317c14-96e9-49c6-b0de-04444bfa46dd.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_36%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp%2Fresize%2Cw_937%2Climit_0)

This color issue is related to the hardware ferrite beads. Replacing the ferrite beads with 0-ohm resistors restores normal colors.

![](https://cdn.nlark.com/yuque/0/2024/jpeg/45576790/1724122126905-c226ce97-ce6f-440b-b011-6d6fd7769d1f.jpeg?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_55%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp%2Fresize%2Cw_937%2Climit_0%2Finterlace%2C1)

![](https://cdn.nlark.com/yuque/0/2024/png/45576790/1724122203978-8f77ad97-3089-4eef-9fd9-755fe5f46588.png?x-oss-process=image%2Fwatermark%2Ctype_d3F5LW1pY3JvaGVp%2Csize_25%2Ctext_Rk9STElOWA%3D%3D%2Ccolor_FFFFFF%2Cshadow_50%2Ct_80%2Cg_se%2Cx_10%2Cy_10%2Fformat%2Cwebp%2Fresize%2Cw_888%2Climit_0)
