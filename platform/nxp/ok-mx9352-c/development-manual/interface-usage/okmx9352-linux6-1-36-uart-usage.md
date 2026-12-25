# OKMX9352 Linux 6.1.36 UART Usage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to the Linux 6.1.36 operating system on the Forlinx OKMX93xx series platform. Other platforms may also refer to it, but differences exist between platforms; customers should make appropriate modifications for their own use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 20/02/2023 | V1.0 | Initial Version |

## Overview

This document describes how to use the UART interfaces on the OKMX93xx series development board.

> **Note:** Please refer to [Kernel and Device Tree Modification](../kernel-device-tree/okmx9352-linux6-1-36-kernel-and-device-tree-modification.md) to confirm which device tree you are using.

## 1. Native Serial Port Usage

### 1.1 Multiplexing a Serial Port

1. This example uses the `uart3` configuration. In `imx93RM_RevD_alpha_customer.pdf`, see *Chapter 27 External Signals and Pin Multiplexing*:

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718871563825-1295139e-9ec0-48dd-93da-aa7003932cf1.png)

2. Modify the corresponding device tree file and add the `&uart` node under `&uart2`.

Device tree: `OKMX93-linux-sdk/OKMX93-linux-kernel/arch/arm64/boot/dts/freescale/OK-MX93-C.dts`

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718871564078-250f536f-0f0f-42a5-ba74-c7a93f3f9002.png)

3. Add the `pinctrl_uart3` pin multiplexing configuration:

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718871564294-8f9f7cf6-2a97-4656-864a-e97053198582.png)

4. Remove or disable other places that use these two pins. Search for `MX93_PAD_GPIO0_IO14` in the device tree file; you will see that both GPIO and LCD use these pins:

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718871564538-86e72803-6e3f-4cbd-be91-1e0853e85168.png)

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718871564937-343127b0-8f06-4d95-b833-da3741e31354.png)

Disable the GPIO node:

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718871565209-eebb25c0-490e-4a3b-a7eb-0455e34a3f54.png)

Disable the LCD node (turn off the RGB-LCD node):

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718871565409-ad9a1f2e-53fe-4a83-bfce-9d790f9f22e2.png)

![](https://cdn.nlark.com/yuque/0/2024/png/44591882/1718871565728-336e0fad-47f5-4dd4-ad83-1da493766dfd.png)

5. Rebuild to generate the `.dtb` file, then replace and flash it.

### 1.2 Operating the Serial Port

Check whether a `ttyLP2` node is generated under `/dev` on the development board; if so, the driver has been loaded successfully.

For test methods, refer to the serial port chapter of the User Manual.
