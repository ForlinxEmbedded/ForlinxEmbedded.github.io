# OK3588 5.10.66 Forlinx Desktop 20.04 Installing a Chinese Input Method

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 30/04/2026 | V1.0 | Initial release |


## Overview

Manually install a Chinese input method on OK3588 5.10.66 Forlinx Desktop 20.04 using an external display.

## Procedure

### 1. Network Connection

Connect the board to the network; this example uses Ethernet:

```text
root@ok3588:~# vi /etc/network/interfaces.d/eth0
root@ok3588:~# ip addr flush dev eth0
root@ok3588:~# systemctl restart networking.service
```text
### 2. Display Operations

![Screen step 1](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-66-forlinx-desktop-20-04-installing-a-chinese-input-method-en/1777538669494_5aa04a71_4283_4483_a6c3_c840087c190e.png)

![Screen step 2](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-66-forlinx-desktop-20-04-installing-a-chinese-input-method-en/1777538706555_a2e37911_8dc1_476f_9599_31409990daf7.png)

![Screen step 3](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-66-forlinx-desktop-20-04-installing-a-chinese-input-method-en/1777538802412_3bd53c99_34a1_4aac_951c_5de8951f1e9d.png)

![Screen step 4](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-66-forlinx-desktop-20-04-installing-a-chinese-input-method-en/1777538856426_f17f13d1_c147_4a61_8378_a3b02fe5e550.png)

![Screen step 5](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-66-forlinx-desktop-20-04-installing-a-chinese-input-method-en/1777538897236_10755ea3_7baf_4d68_ba72_de3a024fb9b2.png)

Enter the password `forlinx`:

![Password prompt](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-66-forlinx-desktop-20-04-installing-a-chinese-input-method-en/1777538933599_26dd9791_86c1_4a7b_a5ad_f69a6dda65c2.png)

Wait for the download to complete:

![Download complete](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-66-forlinx-desktop-20-04-installing-a-chinese-input-method-en/1777538959735_d3e928ed_3787_4a95_850f_05734d13bfb3.png)

**Reboot the development board!**

![Reboot step](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-66-forlinx-desktop-20-04-installing-a-chinese-input-method-en/1777539067851_f17ddca4_1035_4450_a417_b09c3ee55513.png)

![Input method installed](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-66-forlinx-desktop-20-04-installing-a-chinese-input-method-en/1777539116171_65d7e04c_a49f_46ad_a7cf_d37d6dffa158.png)

Installation successful:

![Input method added](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-66-forlinx-desktop-20-04-installing-a-chinese-input-method-en/1777539128704_82ef5007_5e9b_4a1f_94e8_35df189aa1ba.png)

Select it to enter Chinese text:

![Selecting the Chinese input method](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/forlinx-desktop-system/3588/ok3588-5-10-66-forlinx-desktop-20-04-installing-a-chinese-input-method-en/1777539171087_e638e8ef_fd93_4a7a_83ee_6340cb6f2959.png)

> **Note:** An external keyboard is recommended; touch typing automatically generates text and is difficult to control.
