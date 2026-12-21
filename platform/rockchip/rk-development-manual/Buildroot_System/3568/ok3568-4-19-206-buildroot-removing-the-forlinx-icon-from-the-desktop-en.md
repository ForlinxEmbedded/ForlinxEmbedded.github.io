# OK3568 4.19.206 Buildroot Removing the Forlinx Icon from the Desktop

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## Removing Desktop Forlinx Icon

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_Removing_Desktop_Forlinx_Icon/1719646148792_510d1119_3f69_48f8_8b1d_c9e8b8fedadc.png)

/OK3568-linux-source/buildroot/board/rockchip/ok3568/fs-overlay/usr/share/matrix-gui-2.0/menubar.php

Commnet out//echo "<img id = 'logo_img' src= 'images/tex.png'>";

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_Removing_Desktop_Forlinx_Icon/1719646149033_0c3d31fc_d9ff_4f0b_840a_ceec12198db8.png)

Then re-compile the source code of the./build. sh, which will take effect permanently.
