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

![Image](https://cdn.nlark.com/yuque/0/2024/png/45576790/1726736065458-6684cb72-f3c1-446d-8ad1-a2391d697e7d.png)

# Changing the Debug Serial Port
Change to the uart3 base address in OK3568-linux-sdk5.10/kernel/arch/arm64/boot/dts/rockchi/OK3568-C-linux.dtsi.

![Image](https://cdn.nlark.com/yuque/0/2024/png/45576790/1726650717261-c27bfd30-a74a-4e20-8c81-510eeb181ca9.png)

You need to comment out the uart3 section in the device tree, otherwise it will conflict with the debug port.

![Image](https://cdn.nlark.com/yuque/0/2024/png/45576790/1726651261322-94e1e362-9044-4d20-9353-bc7b09fead74.png)

Open OK3568-linux-sdk5.10/kernel/arch/arm64/boot/dts/rockchip/OK3568-C-common.dtsi
Locate the fiq-debugger node and change serial-id and pinctrl-0.

![Image](https://cdn.nlark.com/yuque/0/2024/png/45576790/1726651177644-6a4b8a47-bd39-45b9-a7e7-baff7edb3334.png)

After the modification, run `./build.sh kernel` to build the kernel separately:
Flash the boot.img file under OK3568-linux-sdk5.10/kernel to verify.

# Boot Verification
Use a USB-to-TTL converter to test whether UART3 has been changed to the debug port; the test confirms that it has been changed to uart3.

![Image](https://cdn.nlark.com/yuque/0/2024/png/45576790/1726651393219-d0c4b947-7dc3-4895-a78d-50941b72fe53.png)

![Image](https://cdn.nlark.com/yuque/0/2024/jpeg/45576790/1726651450845-ffd17e63-e780-4940-8a58-b865e4030bd1.jpeg)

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
