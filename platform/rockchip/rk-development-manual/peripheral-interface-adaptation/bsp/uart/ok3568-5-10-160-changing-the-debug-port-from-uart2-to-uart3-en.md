# OK3568 5.10.160 Changing the Debug Port from UART2 to UART3

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 09/01/2026 | V1.0 | Initial release |

## Overview

This article describes how to change the DEBUG port of OK3568 series development boards from UART2 to UART3; users can follow this document. Intended Use This article is mainly applicable to the Linux 5.10 operating system on the Forlinx OK3568 series platform. Other platforms can also refer to it, but there may be differences between different versions of different platforms, and customers need to modify them on their own to suit their own use.

# Obtaining the Serial Port Base Address
You can obtain it from rk3568.dtsi; here uart3 is used as an example.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/uart/ok3568-5-10-160-changing-the-debug-port-from-uart2-to-uart3-en/1726736065458_6684cb72_f3c1_446d_8ad1_a2391d697e7d.png)

# Changing the Debug Serial Port
Change to the uart3 base address in OK3568-linux-sdk5.10/kernel/arch/arm64/boot/dts/rockchi/OK3568-C-linux.dtsi.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/uart/ok3568-5-10-160-changing-the-debug-port-from-uart2-to-uart3-en/1726650717261_c27bfd30_a74a_4e20_8c81_510eeb181ca9.png)

You need to comment out the uart3 section in the device tree, otherwise it will conflict with the debug port.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/uart/ok3568-5-10-160-changing-the-debug-port-from-uart2-to-uart3-en/1726651261322_94e1e362_9044_4d20_9353_bc7b09fead74.png)

Open OK3568-linux-sdk5.10/kernel/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi
Locate the fiq-debugger node and change serial-id and pinctrl-0.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/uart/ok3568-5-10-160-changing-the-debug-port-from-uart2-to-uart3-en/1726651177644_6a4b8a47_bd39_45b9_a7e7_baff7edb3334.png)

After the modification, run `./build.sh kernel` to build the kernel separately:
Flash the boot.img file under OK3568-linux-sdk5.10/kernel to verify.

# Boot Verification
Use a USB-to-TTL converter to test whether UART3 has been changed to the debug port; the test confirms that it has been changed to uart3.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/uart/ok3568-5-10-160-changing-the-debug-port-from-uart2-to-uart3-en/1726651393219_d0c4b947_7dc3_4895_a78d_50941b72fe53.png)

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/uart/ok3568-5-10-160-changing-the-debug-port-from-uart2-to-uart3-en/1726651450845_ffd17e63_e780_4940_8a58_b865e4030bd1.jpeg)

# Additional Notes
After changing the debug interface from UART2 to UART3, UART2 can be multiplexed as a normal UART by adding a node in the device tree.

```shell
&uart2 {
        status = "okay";
        pinctrl-names = "default";
        pinctrl-0 = <&uart2m0_xfer>;
};

```

For boot verification, the /dev/ttyS2 device node can transmit and receive data normally
