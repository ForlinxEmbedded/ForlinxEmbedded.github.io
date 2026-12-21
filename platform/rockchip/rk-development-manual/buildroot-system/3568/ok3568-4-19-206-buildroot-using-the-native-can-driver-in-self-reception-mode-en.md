# OK3568 4.19.206 Buildroot Using the Native CAN Driver in Self-Reception Mode

Document Classification: □ Top Secret □ Secret □ Internal Use ■ Public

## Copyright
Copyright © Baoding Forlinx Embedded Technology Co., Ltd. No part of this manual may be copied, distributed, or reproduced in any form without the prior written permission of the company. Violators will be held legally responsible.

Forlinx respects the copyrights of all graphics and text used in its publications, whether original or license-free.

Drivers and utilities are subject to the copyrights and license terms of their respective manufacturers. Any applicable license fees for operating systems and applications must be calculated or declared separately by the responsible party or its representatives.

## Revision History

| Date | Manual Version | Revision History |
| :---: | :---: | --- |
| 18/12/2026 | V1.0 | Initial release |

## Self-Reception Scheme in the Native CAN Driver

Modify the kernel/arch/arm64/boot/dts/rockchip/rk3568.dtsi file, comment out the following figure, and cancel the configuration of the workround frame. After modification, the TXtoRX of the CAN will be opened automatically. When the original CAN sends the extended frame data, It will take back the data sent by itself for verification. If the verification is not an extended frame, it will send a new frame.

Note: This scheme may trigger an infinite retransmission mechanism when the extended part of the ID contains zeros (e.g., specific IDs with zero extensions). Use with caution.

![Image](https://assets.forlinx.net/docs_assets/images/platform/rockchip/rk-development-manual/Buildroot_System/3568/OK3568_4_19_206_Self_Reception_Scheme_in_the_Native_CAN_Driver/1719647300832_c18532d5_0b4a_4409_86e6_3ba0ac9348c3.png)
