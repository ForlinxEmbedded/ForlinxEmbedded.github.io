# OK3568 5.10.160 Disabling the Debug Serial Console

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 08/10/2024 | V1.0 | Initial release |

## Overview

This article describes how to disable the DEBUG serial console on OK3568 series development boards. Intended Use This article is mainly applicable to the Linux 5.10 operating system on the Forlinx OK3568 series platform. Other platforms can also refer to it, but there may be differences between different versions of different platforms, and customers need to modify them on their own to suit their own use.

**Disabling Print Output in the Kernel**

Remove the UART base address and console-related configuration parameters from OK3568-linux-sdk5.10/kernel/arch/arm64/boot/dts/rockchip/rk3568-linux.dtsi.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/uart/ok3568-5-10-160-disabling-the-debug-serial-console-en/1728350120715_52c0292c_dace_4dc1_8c54_9f926579c715.png)

Open OK3568-linux-sdk5.10/kernel/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi, change serial-id to 0xffffffff, and remove the UART pin multiplexing configuration. Note that the fiq-

debugger node must remain enabled; keeping the fiq-debugger flow is required for the system to boot normally.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/interfaces/bsp/uart/ok3568-5-10-160-disabling-the-debug-serial-console-en/1728350121012_7c236631_ee93_4774_9e48_5d90898c1a35.png)

Then run ./build.sh kernel to build the kernel separately, and flash the boot.img file under OK3568-linux-sdk5.10/kernel.

Additional notes:

After disabling the debug interface, UART2 can be multiplexed as a normal UART by adding a node in the device tree.

&uart2 {

        status = "okay";

        pinctrl-names = "default";

        pinctrl-0 = <&uart2m0_xfer>;

};

For boot verification, the /dev/ttyS2 device node can transmit and receive data normally
