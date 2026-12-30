# OK62xx-C CAN Usage

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright

Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Application Scope

This document mainly applies to Forlinx OK62xx platforms running Linux 6.1.33. Other platforms may also refer to it, but differences exist between platforms; customers should make their own modifications to suit their use.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| — | V1.0 | Initial Version |

## 1. Three CAN Channels Supported on the A-Core

### 1.1 Modification Method

Place the patch file (at the end of this document) in the `/OK62xx-linux-sdk/OK62xx-linux-kernel` directory:

Apply the patch with `patch -p1 < 3can.patch`, then perform a full build.

After the full build, create a bootable TF card and flash the image.

For compilation and flashing procedures, refer to the compilation manual in the user documentation.

After flashing the image, check whether three CAN nodes have been created:

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/interface-usage/ok62xx-c-can-usage/1733886524887_71c27825_104d_4dad_9468_c74b1237e434.png)

The CAN nodes correspond to the registration order as follows:

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/interface-usage/ok62xx-c-can-usage/1733886543227_ef65bb33_071e_4f20_9dd8_aec1ec2c34d3.png)

- `20701000.mcan` corresponds to `main_can`, node `can0`

`4e00000.can` corresponds to `mcu_can0`, node `can1`

`4e10000.can` corresponds to `mcu_can1`, node `can2`

If the three nodes `can0`, `can1`, and `can2` appear in an unstable order, use the following method to lock the names of `can0`, `can1`, and `can2`:

Open `/etc/udev/rules.d/` in the file system, add `3can.rules`, and add the following information to the file:

KERNELS=="20701000.mcan",NAME="a_can0"

KERNELS=="4e00000.can",NAME="m_can0"

KERNELS=="4e10000.can",NAME="m_can1"

### 1.2 Test Method

Refer to section 3.7 (CAN test) of the online Software User Manual.

### 1.3 Hardware Jumper-Wire Method

The development board already has two CAN channels. To bring out the third CAN channel, locate the connector pins and remove the peripheral circuitry on the base board for those two pins so that the core-board pins are routed directly, avoiding interference with CAN communication.

Note: the CAN_TX pin of the third channel also controls the heartbeat LED on the core board. Once this pin is used for CAN, the heartbeat LED will blink abnormally; this can be ignored and does not affect CAN functionality. If the board requires a heartbeat LED, reserve another general-purpose GPIO pin on the base board.

The procedure for bringing out the third CAN channel is as follows:

Locate the pin positions using the pin multiplexing table: RU3 and RU5.

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/interface-usage/ok62xx-c-can-usage/1747702826589_7aca2218_1b60_4ed4_ade6_1b3fc6194f54.png)

Find the pin locations in the development board schematic:

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/interface-usage/ok62xx-c-can-usage/1747703604195_a16eb5dd_1d05_4603_b90f_a50709a2e16a.png)

RU5 is left floating on the base board, so wire CAN_TX directly from the connector. RU3 has peripheral circuitry; remove R260, DT25, and C201, then wire CAN_RX from it.

![](https://assets.forlinx.net/docs_assets/images/platform/ti/ok62xx-c/development-manual/interface-usage/ok62xx-c-can-usage/1747789736716_16a6cfe6_9192_4578_95c5_730f37e6f556.png)
