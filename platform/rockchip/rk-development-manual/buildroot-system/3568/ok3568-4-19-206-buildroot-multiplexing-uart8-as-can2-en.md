# OK3568 4.19.206 Buildroot Multiplexing UART8 as CAN2

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## UART8 Multiplexed as CAN2

**Note: When UART8 is multiplexed as CAN2, Bluetooth functionality will be unavailable.**

Refer to the OK3568 hardware documentation/user manual, specifically the “FET3568-C Pin Multiplexing Reference Table,” to identify:

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_UART8_Multiplexed_as_CAN2/1719647293223_93f6499b_ce5b_4bba_acc3_77f5526302da.png)

Modify the device tree.

OK3568-linux-source/kernel/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi

Modify status = “okay” in \&can2.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_UART8_Multiplexed_as_CAN2/1719647293438_7ac082c3_db48_48d4_b6ad_6b8a25e137ea.png)

Modify status=”disabled” in \&uart8.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Buildroot_UART8_Multiplexed_as_CAN2/1719647293605_0fd7add3_1a76_4e90_aea6_e73f57d017de.png)

After modifications are completed, return to the OK3568-linux-source directory and execute ./build.sh kernel. Once the compilation is finished, only flash the following boot image file:

OK3568-linux-source/kernel/boot.img

At this point, the software modifications are complete. For hardware connections, please refer to our company’s hardware design documentation. If successful, the CAN2 interface will appear in the terminal output when using the ifconfig command.
