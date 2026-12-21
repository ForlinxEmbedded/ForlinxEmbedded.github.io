# OK3568 4.19.206 Buildroot Removing the Forlinx App Launcher String from the Desktop

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## Removing Desktop Forlinx App Launcher String

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_Removing_Desktop_Forlinx_App_Launcher_String/1719646153905_89f4cf7e_918a_4e0b_9b3b_f01e0f262b42.png)

Modify related documents:

/OK3568-linux-source/buildroot/board/rockchip/ok3568/fs-overlay/usr/share/matrix-gui-2.0/submenu.php

Commnet out:

//$menu_title = ($submenu == "main_menu") ? "Forlinx App Launcher v2 p".($current_page+1) : $submenu_entry\["Name"]." Submenu p".($current_page+1);

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_Removing_Desktop_Forlinx_App_Launcher_String/1719646154127_c12f2124_a8e4_4136_bcdc_ca13c2d78c75.png)

Then re-compile the source code of the./build. sh, which will take effect permanently.
